from random import Random
from types import SimpleNamespace

import pytest
from oracle import solve_optimal

from mapf.core import Agent, Grid, Scenario, check_scenario, status
from mapf.planners import prioritized
from mapf.validate import validate


def _follow_scenario():
    return Scenario(
        "PP-serbest-takip",
        Grid.from_rows(["...."]),
        (Agent(0, (1, 0), (3, 0)), Agent(1, (0, 0), (2, 0))),
    )


def _valid_pp_plan(scenario, soc, makespan):
    assert not check_scenario(scenario)
    result = prioritized.plan(scenario)
    assert result.status == status.COZULDU
    report = validate(scenario, result.plan)
    assert report.valid, report.violations
    assert (report.soc, report.makespan) == (soc, makespan)
    return result.plan


def test_dar_gecitte_bosalan_hucreye_ayni_adimda_girilebilir():
    plan = _valid_pp_plan(_follow_scenario(), soc=4, makespan=2)
    assert plan[1][1:] == plan[0][:-1]


def test_cep_cikisi_doluysa_ajan_gecide_girmeden_bekler():
    scenario = Scenario(
        "PP-cepte-bekleme",
        Grid.from_rows(["......", "#.####"]),
        (Agent(0, (0, 0), (5, 0)), Agent(1, (1, 1), (0, 0))),
    )
    plan = _valid_pp_plan(scenario, soc=8, makespan=5)
    assert plan[0][1] == (1, 0)
    assert plan[1] == [(1, 1), (1, 1), (1, 0), (0, 0)]


def test_ters_kenar_gecisi_yerine_alternatif_rota_kullanilir():
    scenario = Scenario(
        "PP-ters-kenar",
        Grid.from_rows(["..", ".."]),
        (Agent(0, (0, 0), (1, 0)), Agent(1, (1, 0), (0, 0))),
    )
    plan = _valid_pp_plan(scenario, soc=4, makespan=3)
    assert plan[1] == [(1, 0), (1, 1), (0, 1), (0, 0)]


def test_hedefinde_baslayan_ajan_cebe_cekilip_geri_donebilir():
    scenario = Scenario(
        "PP-baslangic-hedef",
        Grid.from_rows(["...", "#.#"]),
        (Agent(0, (0, 0), (2, 0)), Agent(1, (1, 0), (1, 0))),
    )
    plan = _valid_pp_plan(scenario, soc=4, makespan=2)
    assert plan[1] == [(1, 0), (1, 1), (1, 0)]


def test_son_varistan_sonra_park_edilen_hucre_kapali_kalir():
    scenario = Scenario(
        "PP-kalici-park",
        Grid.from_rows([".....", "....."]),
        (Agent(0, (2, 1), (2, 0)), Agent(1, (0, 0), (4, 0))),
    )
    plan = _valid_pp_plan(scenario, soc=7, makespan=6)
    assert plan[0][1] not in plan[1][1:]


@pytest.mark.parametrize("expiring_agent", [0, 1])
def test_rezervasyon_sirasinda_sure_dolarsa_kismi_plan_donmez(monkeypatch, expiring_agent):
    elapsed = 0.0
    clock = SimpleNamespace(perf_counter=lambda: elapsed)
    add_path = prioritized.ReservationTable.add_path
    scenario = _follow_scenario()

    def add_path_with_clock(table, path):
        nonlocal elapsed
        add_path(table, path)
        if path[0] == scenario.agents[expiring_agent].start:
            elapsed = 1.0

    monkeypatch.setattr(prioritized, "time", clock)
    monkeypatch.setattr("mapf.search.astar.time", clock)
    monkeypatch.setattr(prioritized.ReservationTable, "add_path", add_path_with_clock)

    result = prioritized.plan(scenario, time_limit_s=1.0)

    assert result.status == status.ZAMAN_ASIMI
    assert result.plan is None
    assert result.info["failed_agent"] == expiring_agent
    assert result.stats["low_level_calls"] == expiring_agent + 1
    assert result.stats["high_level_nodes"] is None
    assert result.stats["runtime_s"] == 1.0


def _small_scenario(seed: int, width: int, agent_count: int) -> Scenario:
    rng = Random(seed)
    height = 3
    cells = [(x, y) for y in range(height) for x in range(width)]
    obstacle = rng.choice(cells)
    grid = Grid.from_rows([
        "".join("#" if (x, y) == obstacle else "." for x in range(width))
        for y in range(height)
    ])
    free_cells = list(grid.free_cells())
    starts = rng.sample(free_cells, agent_count)
    goals = rng.sample(free_cells, agent_count)
    agents = tuple(Agent(i, start, goal) for i, (start, goal) in enumerate(zip(starts, goals)))
    return Scenario(f"PP-tarama-{seed:02d}", grid, agents)


def test_sabit_tohumlu_pp_taramasi():
    groups = (
        (range(0, 20), 3, 2),
        (range(20, 40), 3, 3),
        (range(40, 60), 4, 3),
    )
    seen = set()
    solved = optimal = 0
    pp_limited_seeds = []
    unsolvable_seeds = []
    for seeds, width, agent_count in groups:
        for seed in seeds:
            scenario = _small_scenario(seed, width, agent_count)
            label = f"{scenario.id}: {scenario.grid.rows}, {scenario.agents}"
            assert not check_scenario(scenario), label
            signature = (scenario.grid.rows, scenario.agents)
            assert signature not in seen, label
            seen.add(signature)

            result = prioritized.plan(scenario)
            assert result.status in {status.COZULDU, status.COZUM_BULUNAMADI}, (
                f"{label}: PP durumu {result.status}"
            )
            assert result.stats["high_level_nodes"] is None, label

            reference = solve_optimal(scenario)
            if reference is not None:
                reference_soc, reference_plan = reference
                reference_report = validate(scenario, reference_plan)
                assert reference_report.valid and reference_report.soc == reference_soc, label

            if result.status == status.COZULDU:
                report = validate(scenario, result.plan)
                assert report.valid, (label, report.violations)
                assert reference is not None and report.soc >= reference[0], label
                solved += 1
                optimal += report.soc == reference[0]
            else:
                assert result.plan is None, label
                if reference is None:
                    unsolvable_seeds.append(seed)
                else:
                    pp_limited_seeds.append(seed)

    assert len(seen) >= 50
    assert solved > 0
    print(
        f"PP taraması: {len(seen)} senaryo, {solved} doğrulanmış PP planı "
        f"({optimal} optimum, {solved - optimal} optimumdan yüksek), "
        f"{len(pp_limited_seeds)} çözülebilir ancak PP plan bulamadı {pp_limited_seeds}, "
        f"{len(unsolvable_seeds)} referansla kanıtlı çözümsüz {unsolvable_seeds}."
    )
