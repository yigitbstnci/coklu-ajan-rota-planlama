"""G-030. Bağımsız ortak durum araması ve küçük çizelge kontrolleri."""
import json
from itertools import permutations
from math import inf
from pathlib import Path

import pytest
from oracle import solve_optimal

from mapf import __main__ as cli
from mapf.core import Agent, Grid, Scenario, status
from mapf.core.constraints import AgentConstraints, EdgeConstraint, VertexConstraint
from mapf.generation.generator import generate_scenario
from mapf.planners.gate import assignments, distance, fixed_path, schedule
from mapf.runner import run_scenario

OPTIONS = dict(strategy="scheduled", heuristic="bfs")
GRID = Grid.from_rows(["..#..", ".....", "..#.."])


def solve(scenario):
    return run_scenario(scenario, "cbs", 2, OPTIONS)


@pytest.mark.parametrize("seed", range(1, 21))
def test_small_against_joint_dijkstra(seed):
    scenario = generate_scenario("bottleneck", 2, seed, width=5, height=3)
    optimum, _ = solve_optimal(scenario)
    result = solve(scenario)
    assert result.status == status.COZULDU and result.report.valid
    assert result.planner_result.info["lower_bound"] <= optimum == result.soc


@pytest.mark.parametrize("n", [3, 4, 5, 6])
def test_dp_matches_all_orders(n):
    s = generate_scenario("bottleneck", n, 19, width=7, height=5)
    base = schedule(s, inf)

    def cost(order):
        total, last, t = 0, None, -5
        for a in order:
            side = a.start[0] < 3
            t = max(distance(a.start, (3, 2)), t + (1 if last == side else 3))
            total += t + distance(a.goal, (3, 2))
            last = side
        return total

    assert base.lower_bound == min(map(cost, permutations(s.agents)))
    for candidate in assignments(s, base):
        assert sorted(candidate.slots.values()) == sorted(base.slots.values())
        for a in s.agents:
            assert candidate.slots[a.id] >= distance(a.start, base.gate)


def test_vertex_edge_and_deadline():
    a = Agent(0, (0, 1), (4, 1))
    base = schedule(Scenario("single", GRID, (a,)), inf)
    assert fixed_path(GRID, a, AgentConstraints(0), base, 0).status == status.ZAMAN_ASIMI
    for c in [VertexConstraint(0, (2, 1), 2), VertexConstraint(0, a.goal, 8),
              EdgeConstraint(0, (1, 1), (2, 1), 1)]:
        assert fixed_path(GRID, a, AgentConstraints(0, [c]), base, inf).path is None


def test_no_special_case_by_name():
    for s in [Scenario("bottleneck", GRID, (Agent(0, (0, 0), (1, 0)),)),
              Scenario("bottleneck", Grid.from_rows([".....", ".....", "..#.."]),
                       (Agent(0, (0, 0), (4, 0)),))]:
        result = solve(s)
        assert result.planner_result.info["source"] == "fallback"
        assert result.soc == solve_optimal(s)[0]


def test_failed_assignment_falls_back_without_slot_constraints():
    s = generate_scenario("bottleneck", 3, 6, width=5, height=3)
    assert schedule(s, inf).lower_bound == 15
    result = solve(s)
    assert result.planner_result.info["source"] == "fallback"
    assert result.soc == solve_optimal(s)[0] == 18
    assert result.planner_result.stats["fixed_calls"] > 0
    assert result.planner_result.stats["low_level_calls"] > 0


def test_zero_budget_never_returns_plan():
    s = generate_scenario("bottleneck", 20, 33)
    r = run_scenario(s, "cbs", 0, OPTIONS)
    assert r.status == status.ZAMAN_ASIMI and r.planner_result.plan is None


def test_cli_end_to_end(tmp_path):
    example = Path(__file__).resolve().parents[1] / "scenarios/generated/bottleneck-a08-s11.json"
    target = tmp_path / "result.json"
    assert cli.main([str(example), "--planner", "cbs", "--cbs-strategy", "scheduled",
                     "--heuristic", "bfs", "--json", str(target)]) == 0
    row = json.loads(target.read_text(encoding="utf-8"))
    assert row["soc"] == 260 and row["status"] == "COZULDU"
    assert row["info"]["strategy"] == "scheduled"


def test_evidence_table(capsys):
    from scripts.audit_gate import report

    folder = Path(__file__).resolve().parents[1] / "docs/g-030"
    report(folder)
    assert capsys.readouterr().out == (folder / "sonuclar.md").read_text(encoding="utf-8")


def test_changed_slot_is_rejected(tmp_path):
    from scripts.audit_gate import check

    src = Path(__file__).resolve().parents[1] / "docs/g-030/scheduled"
    dest = tmp_path / "scheduled"
    dest.mkdir()
    (dest / "metadata.json").write_bytes((src / "metadata.json").read_bytes())
    row = json.loads((src / "runs.jsonl").read_text(encoding="utf-8").splitlines()[0])
    row["info"]["slots"]["1"] += 1
    (dest / "runs.jsonl").write_text(json.dumps(row), encoding="utf-8")
    with pytest.raises(ValueError, match="Çizelge ile rota"):
        check(tmp_path, "scheduled")
