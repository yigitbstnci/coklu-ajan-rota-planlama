import json
from math import perm
from random import Random
from types import SimpleNamespace

import oracle
import pytest

from mapf.core import Agent, Grid, Scenario, check_scenario, status
from mapf.planners import cbs
from mapf.runner import run_scenario
from mapf.search import astar
from mapf.validate import validate


CROSS = ("#.#", "...", "#.#")
SMALL_MAPS = (
    ("...", "...", "..."),
    ("...", ".#.", "..."),
    ("....", "#.##"),
    ("....",),
)
SEEDS = [(2, seed) for seed in range(1, 17)] + [(3, seed) for seed in range(17, 33)]
CBS_TIME_LIMIT_S = 0.25


def test_dort_ajan_bos_hucre_olmadan_halka_boyunca_ilerler():
    scenario = Scenario(
        "CBS-dortlu-halka",
        Grid.from_rows(["..", ".."]),
        (
            Agent(0, (0, 0), (1, 0)),
            Agent(1, (1, 0), (1, 1)),
            Agent(2, (1, 1), (0, 1)),
            Agent(3, (0, 1), (0, 0)),
        ),
    )

    result = run_scenario(scenario, planner="cbs", time_limit_s=CBS_TIME_LIMIT_S)

    assert result.status == status.COZULDU
    assert result.report.valid and result.soc == 4
    assert result.report.costs == {agent.id: 1 for agent in scenario.agents}
    stats = result.planner_result.stats
    assert stats["high_level_nodes"] == 0
    assert stats["high_level_generated"] == 1
    assert stats["low_level_calls"] == 4


def test_uc_ajan_kavsaginda_ayni_ajanin_onceki_kisitlari_korunur(monkeypatch):
    scenario = Scenario(
        "CBS-uclu-kavsak",
        Grid.from_rows(CROSS),
        (
            Agent(0, (1, 0), (1, 2)),
            Agent(1, (0, 1), (2, 1)),
            Agent(2, (2, 1), (1, 0)),
        ),
    )
    make_constraints = cbs.AgentConstraints
    observed = set()

    def observe(agent_id, constraints=()):
        table = make_constraints(agent_id, constraints)
        center_blocks = tuple(t for t in (1, 2) if table.is_vertex_blocked((1, 1), t))
        observed.add(center_blocks)
        return table

    monkeypatch.setattr(cbs, "AgentConstraints", observe)
    result = run_scenario(scenario, planner="cbs", time_limit_s=CBS_TIME_LIMIT_S)

    assert result.status == status.COZULDU
    assert result.report.valid and result.soc == 9
    assert (1, 2) in observed  # Bir ajan, art arda iki adımda merkeze giremez.
    assert result.planner_result.stats["high_level_nodes"] > 1


def test_hedefinde_baslayan_ajan_iki_gecis_bitince_kavsaga_doner():
    center = (1, 1)
    scenario = Scenario(
        "CBS-kavsakta-park",
        Grid.from_rows(CROSS),
        (Agent(0, center, center), Agent(1, (0, 1), (2, 1)), Agent(2, (2, 1), (1, 2))),
    )

    result = run_scenario(scenario, planner="cbs", time_limit_s=CBS_TIME_LIMIT_S)

    assert result.status == status.COZULDU
    assert result.report.valid and result.soc == 8
    paths = result.planner_result.plan
    assert paths[0][1] != center
    last_crossing = max(
        t for agent in (1, 2) for t, cell in enumerate(paths[agent]) if cell == center
    )
    assert result.report.costs[0] > last_crossing


def test_catismalar_taranirken_sure_dolarsa_kok_plan_kabul_edilmez(monkeypatch):
    scenario = Scenario(
        "CBS-taramada-sure",
        Grid.from_rows(["...", "..."]),
        (Agent(0, (0, 0), (2, 0)), Agent(1, (0, 1), (2, 1))),
    )
    elapsed = 0.0
    clock = SimpleNamespace(perf_counter=lambda: elapsed)
    at = cbs._at

    def advance_during_scan(path, t):
        nonlocal elapsed
        elapsed = 1.0
        return at(path, t)

    monkeypatch.setattr(cbs, "time", clock)
    monkeypatch.setattr(astar, "time", clock)
    monkeypatch.setattr(cbs, "_at", advance_during_scan)

    result = run_scenario(scenario, planner="cbs", time_limit_s=1.0)

    assert result.status == result.planner_result.status == status.ZAMAN_ASIMI
    assert result.planner_result.plan is None
    assert result.soc is None and result.makespan is None
    stats = result.planner_result.stats
    assert stats["low_level_calls"] == 2
    assert stats["high_level_nodes"] == 0
    assert stats["high_level_generated"] == 1
    assert stats["runtime_s"] == 1.0


def _small_scenario(agent_count: int, seed: int) -> Scenario:
    rng = Random(seed)
    grid = Grid.from_rows(SMALL_MAPS[(seed - 1) % len(SMALL_MAPS)])
    cells = list(grid.free_cells())
    starts = rng.sample(cells, agent_count)
    goals = rng.sample(cells, agent_count)
    agents = tuple(Agent(i, start, goal) for i, (start, goal) in enumerate(zip(starts, goals)))
    return Scenario(f"CBS-a{agent_count}-s{seed:02d}", grid, agents)


@pytest.mark.parametrize("agent_count,seed", SEEDS, ids=[f"a{n}-s{s:02d}" for n, s in SEEDS])
@pytest.mark.parametrize("strategy,heuristic", [
    ("first", "manhattan"), ("first-cache", "manhattan"), ("cardinal", "manhattan"),
    ("cardinal-bypass", "manhattan"), ("cardinal-bypass", "bfs"),
])
def test_sabit_tohumda_cbs_referans_optimumuyla_uyumlu(agent_count, seed, strategy, heuristic):
    scenario = _small_scenario(agent_count, seed)
    assert not check_scenario(scenario)
    state_bound = perm(scenario.grid.num_free(), agent_count) * 2**agent_count
    assert state_bound <= 4032 <= oracle.MAX_STATES

    try:
        reference = oracle.solve_optimal(scenario)
    except RuntimeError as exc:
        print(f"{scenario.id} REFERANS_TAMAMLANMADI: {exc}")
        raise

    result = cbs.plan(scenario, CBS_TIME_LIMIT_S, options={"heuristic": heuristic, "strategy": strategy})
    report = validate(scenario, result.plan) if result.plan is not None else None
    print(json.dumps({
        "id": scenario.id,
        "grid": scenario.grid.rows,
        "agents": [(agent.start, agent.goal) for agent in scenario.agents],
        "reference_status": "COZULDU" if reference is not None else "KANITLI_COZUMSUZ",
        "reference_soc": reference[0] if reference is not None else None,
        "cbs_status": result.status,
        "cbs_soc": report.soc if report is not None else None,
        "cbs_valid": report.valid if report is not None else None,
    }))

    if report is not None:
        assert report.valid, report.violations

    if reference is None:
        assert result.plan is None
        assert result.status in {status.COZUM_BULUNAMADI, status.ZAMAN_ASIMI}
        return

    reference_soc, reference_plan = reference
    reference_report = validate(scenario, reference_plan)
    assert reference_report.valid and reference_report.soc == reference_soc
    assert result.status == status.COZULDU
    assert report is not None and report.soc == reference_soc
