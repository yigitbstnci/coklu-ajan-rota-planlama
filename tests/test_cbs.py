import json
from dataclasses import replace
from inspect import signature
from pathlib import Path
from types import SimpleNamespace

import pytest
from oracle import solve_optimal

from mapf import __main__ as cli
from mapf.core import Agent, Grid, Scenario, load_scenario, status
from mapf.core.constraints import EdgeConstraint, VertexConstraint
from mapf.planners import cbs
from mapf.runner import run_scenario
from mapf.search import astar
from mapf.validate import validate


SCENARIOS = Path(__file__).resolve().parents[1] / "scenarios"


def _scen(name):
    return load_scenario(SCENARIOS / f"{name}.json")


def _observe_searches(monkeypatch, before_search=None):
    search = cbs.space_time_astar
    search_signature = signature(search)
    calls = []

    def observe(*args, **kwargs):
        bound = search_signature.bind(*args, **kwargs)
        bound.apply_defaults()
        if before_search is not None:
            before_search(len(calls), bound.arguments["deadline"])
        result = search(*args, **kwargs)
        calls.append((bound.arguments, result))
        return result

    monkeypatch.setattr(cbs, "space_time_astar", observe)
    return calls


def _observe_constraints(monkeypatch):
    make_constraints = cbs.AgentConstraints
    calls = []

    def observe(agent_id, constraints=()):
        snapshot = tuple(constraints)
        table = make_constraints(agent_id, snapshot)
        if snapshot:
            calls.append((agent_id, snapshot, table))
        return table

    monkeypatch.setattr(cbs, "AgentConstraints", observe)
    return calls


def _assert_search_counts(stats, calls):
    assert stats["low_level_calls"] == len(calls)
    assert stats["low_level_expanded"] == sum(result.expanded for _, result in calls)
    assert stats["low_level_generated"] == sum(result.generated for _, result in calls)


@pytest.mark.parametrize("name,expected_soc", [("S-001", 9), ("S-001-K", 8), ("S-003-cep", 11)])
@pytest.mark.parametrize("heuristic", ["manhattan", "bfs"])
def test_kucuk_senaryolar_referans_optimumuna_ulasir(name, expected_soc, heuristic):
    scenario = _scen(name)
    optimal_soc, reference_plan = solve_optimal(scenario)
    reference_report = validate(scenario, reference_plan)
    assert reference_report.valid and reference_report.soc == optimal_soc == expected_soc

    result = run_scenario(scenario, planner="cbs", options={"heuristic": heuristic})

    assert result.status == result.planner_result.status == status.COZULDU
    assert result.report.valid and result.soc == expected_soc


def test_dugum_catismasi_kavsakta_beklemeyle_cozulur():
    scenario = _scen("S-001")
    result = run_scenario(scenario, planner="cbs")
    assert result.status == status.COZULDU
    assert result.report.valid and (result.soc, result.makespan) == (9, 5)

    plan = result.planner_result.plan
    center = (2, 2)
    assert sum(path[2] == center for path in plan.values()) == 1
    assert sum(path[3] == center for path in plan.values()) == 1
    assert run_scenario(scenario, planner="cbs").planner_result.plan == plan


def test_ters_kenar_kisiti_iki_yonde_kalkis_adiminda_eklenir(monkeypatch):
    scenario = Scenario(
        "CBS-ters-kenar",
        Grid.from_rows(["..", ".."]),
        (Agent(0, (0, 0), (1, 0)), Agent(1, (1, 0), (0, 0))),
    )
    constraints = _observe_constraints(monkeypatch)
    result = run_scenario(scenario, planner="cbs")

    assert result.status == status.COZULDU
    assert result.report.valid and result.soc == solve_optimal(scenario)[0] == 4
    assert {snapshot[0] for _, snapshot, _ in constraints[:2]} == {
        EdgeConstraint(0, (0, 0), (1, 0), 0),
        EdgeConstraint(1, (1, 0), (0, 0), 0),
    }


def test_kisa_rota_bittikten_sonra_hedefte_catismasi_bulunur(monkeypatch):
    scenario = Scenario(
        "CBS-kalici-hedef",
        Grid.from_rows([".....", "##.##"]),
        (Agent(0, (2, 1), (2, 0)), Agent(1, (0, 0), (4, 0))),
    )
    calls = _observe_searches(monkeypatch)
    constraints = _observe_constraints(monkeypatch)
    result = run_scenario(scenario, planner="cbs")

    assert result.status == status.COZULDU
    assert result.report.valid and result.soc == solve_optimal(scenario)[0] == 7
    assert calls[0][1].path == [(2, 1), (2, 0)]
    assert {snapshot[0] for _, snapshot, _ in constraints[:2]} == {
        VertexConstraint(0, (2, 0), 2),
        VertexConstraint(1, (2, 0), 2),
    }
    assert result.planner_result.plan[0][-2:] == [(2, 1), (2, 0)]


def test_hedefinde_baslayan_ajan_gecidi_acmak_icin_ayrilip_doner():
    scenario = Scenario(
        "CBS-baslangic-hedef",
        Grid.from_rows(["...", "#.#"]),
        (Agent(0, (0, 0), (2, 0)), Agent(1, (1, 0), (1, 0))),
    )
    result = run_scenario(scenario, planner="cbs")

    assert result.status == status.COZULDU
    assert result.report.valid and result.soc == solve_optimal(scenario)[0] == 4
    assert result.planner_result.plan[1] == [(1, 0), (1, 1), (1, 0)]


def test_kardes_dallar_yalitilir_ve_yalniz_kisitlanan_ajan_yeniden_planlanir(monkeypatch):
    scenario = _scen("S-001")
    agents_by_start = {agent.start: agent.id for agent in scenario.agents}
    calls = _observe_searches(monkeypatch)
    constraints = _observe_constraints(monkeypatch)
    result = run_scenario(scenario, planner="cbs")

    assert result.status == status.COZULDU and result.report.valid
    assert len(calls) == 4
    assert {agents_by_start[args["start"]] for args, _ in calls[:2]} == {0, 1}
    for args, _ in calls[:2]:
        assert args["constraints"].last_block_time((2, 2)) == -1

    assert len(constraints) == 2
    assert constraints[0][2] is not constraints[1][2]
    assert {agent for agent, _, _ in constraints} == {0, 1}
    for (args, _), (agent, snapshot, table) in zip(calls[2:], constraints):
        assert agents_by_start[args["start"]] == agent
        assert args["constraints"] is table
        assert snapshot == (VertexConstraint(agent, (2, 2), 2),)

    stats = result.planner_result.stats
    assert stats["high_level_nodes"] == 1
    assert stats["high_level_generated"] == 3
    _assert_search_counts(stats, calls)


@pytest.mark.parametrize("expiring_search", [1, 3], ids=["kok", "ikinci-cocuk"])
def test_tum_alt_aramalar_ayni_sure_sinirini_kullanir(monkeypatch, expiring_search):
    elapsed = 10.0
    clock = SimpleNamespace(perf_counter=lambda: elapsed)
    monkeypatch.setattr(cbs, "time", clock)
    monkeypatch.setattr(astar, "time", clock)

    def advance_clock(index, deadline):
        nonlocal elapsed
        assert deadline == 10.25
        elapsed = deadline if index == expiring_search else elapsed + 0.01

    calls = _observe_searches(monkeypatch, advance_clock)
    result = run_scenario(_scen("S-001"), planner="cbs", time_limit_s=0.25)

    assert len(calls) == expiring_search + 1
    assert all(search.status == astar.BULUNDU for _, search in calls[:-1])
    assert calls[-1][1].status == astar.ZAMAN_ASIMI
    assert result.status == result.planner_result.status == status.ZAMAN_ASIMI
    assert result.planner_result.plan is None
    assert result.soc is None and result.makespan is None
    _assert_search_counts(result.planner_result.stats, calls)


def test_kisitli_alt_aramalar_yol_bulamazsa_cozum_bulunamadi_doner(monkeypatch):
    search = cbs.space_time_astar

    def bounded_search(grid, start, goal, constraints, heuristic, **kwargs):
        t_max = 0 if constraints.max_time() else None
        return search(grid, start, goal, constraints, heuristic, t_max=t_max, **kwargs)

    monkeypatch.setattr(cbs, "space_time_astar", bounded_search)
    result = run_scenario(_scen("S-001"), planner="cbs")

    assert result.status == result.planner_result.status == status.COZUM_BULUNAMADI
    assert result.planner_result.plan is None
    assert result.soc is None and result.makespan is None
    assert result.known_unsolvable is False
    assert result.planner_result.stats["high_level_nodes"] == 1
    assert result.planner_result.stats["high_level_generated"] == 1


def test_senaryo_etiketi_cbs_planini_ve_durumunu_degistirmez():
    scenario = _scen("S-001")
    unmarked = run_scenario(scenario, planner="cbs")
    marked = run_scenario(replace(scenario, known_unsolvable=True), planner="cbs")

    assert unmarked.status == marked.status == status.COZULDU
    assert unmarked.soc == marked.soc == 9
    assert unmarked.planner_result.plan == marked.planner_result.plan
    assert unmarked.known_unsolvable is False and marked.known_unsolvable is True


def test_cli_cbs_genel_seceneklerle_dogrulanmis_json_yazar(tmp_path, capsys):
    output = tmp_path / "cbs.json"
    code = cli.main([
        str(SCENARIOS / "S-001.json"), "--planner", "cbs", "--heuristic", "bfs",
        "--frames", "--json", str(output),
    ])
    assert code == 0
    printed = capsys.readouterr().out
    assert "Planlayıcı: cbs (sezgisel: bfs)" in printed
    assert "SoC = 9, makespan = 5" in printed and "t = 5" in printed
    data = json.loads(output.read_text(encoding="utf-8"))
    assert data["status"] == data["planner_status"] == status.COZULDU
    assert data["validation"]["valid"] and data["stats"]["high_level_nodes"] == 1


def test_cli_cozumsuz_koridor_sure_sinirinda_etiketi_ayri_yazar(tmp_path, capsys):
    output = tmp_path / "koridor.json"
    code = cli.main([
        str(SCENARIOS / "S-002-koridor.json"), "--planner", "cbs", "--time-limit", "0.05",
        "--json", str(output),
    ])
    assert code == 0
    printed = capsys.readouterr().out
    assert "Sonuç: ZAMAN_ASIMI" in printed
    assert "Senaryo etiketi: kanıtlı çözümsüz" in printed
    data = json.loads(output.read_text(encoding="utf-8"))
    assert data["status"] == data["planner_status"] == status.ZAMAN_ASIMI
    assert data["known_unsolvable"] is True
    assert data["soc"] is data["makespan"] is data["plan"] is None
