import json
import random
from itertools import product
from math import inf

import pytest
from oracle import solve_optimal

from mapf.core import Agent, Grid, Scenario, check_scenario, load_scenario
from mapf.generation import PARAMETRIC_TYPES, GenerationParameterError, generate_scenario, scenario_bytes
from mapf.generation.generator import free_space_connected, obstacle_count
from mapf.planners.gate import schedule
from mapf.runner import run_scenario
from scripts.generate_layouts import batch
from scripts.geometry_experiment import cases


def make(kind, m=42, a=101, **opts):
    return generate_scenario(kind, 20, map_seed=m, agent_seed=a, **opts)


@pytest.mark.parametrize("kind", PARAMETRIC_TYPES)
def test_independent_streams(kind):
    state = random.getstate()
    scenarios = [make(kind, a=a) for a in (101, 102, 103)]
    assert len({s.grid.rows for s in scenarios}) == 1
    assert len({s.agents for s in scenarios}) == 3
    assert len({make(kind, m=m).grid.rows for m in (42, 43, 44)}) == 3
    assert scenario_bytes(scenarios[0]) == scenario_bytes(make(kind))
    assert random.getstate() == state
    for seed in range(20):
        s = make(kind, m=seed)
        assert free_space_connected(s.grid) and not check_scenario(s)
        assert len({cell for agent in s.agents for cell in (agent.start, agent.goal)}) == 40
        assert generate_scenario(kind, 12, map_seed=seed, agent_seed=105).grid == s.grid


@pytest.mark.parametrize("ratio", [0.1, 0.2, 0.3])
def test_exact_ratio_and_clustering(ratio):
    grids = [make("random", obstacle_ratio=ratio, clustering=c).grid for c in (0, 1)]
    assert grids[0] != grids[1]
    for g in grids:
        assert 1024 - g.num_free() == obstacle_count(1024, ratio)


def test_layout_parameters():
    s = make("warehouse", shelf_width=3, shelf_height=5, aisle_width=2)
    p = s.generator["parameters"]
    assert p["shelf_columns"][1] - p["shelf_columns"][0] == 5
    assert p["shelf_rows"][1] - p["shelf_rows"][0] == 7
    assert 1024-s.grid.num_free() == len(p["shelf_columns"]) * len(p["shelf_rows"]) * 15
    tree = make("maze", braid=0)
    opened = make("maze", braid=1)
    assert tree.generator["parameters"]["dead_ends"] > opened.generator["parameters"]["dead_ends"]
    r = make("multi_room", room_count=6, connections=2)
    assert len(r.generator["parameters"]["doors"]) == 10
    assert len(r.generator["parameters"]["rooms"]) == 6 and free_space_connected(r.grid)


@pytest.mark.parametrize("opts", [
    dict(map_seed=42), dict(agent_seed=101), dict(map_seed=42, agent_seed=False),
    dict(seed=11, map_seed=42, agent_seed=101), dict(seed=1, shelf_width=3),
    dict(map_seed=42, agent_seed=101, door_count=2, door_y=3),
    dict(map_seed=42, agent_seed=101, corridor_length=7, wall_x=30),
    dict(map_seed=42, agent_seed=101, unknown=1),
])
def test_ambiguous_or_invalid(opts):
    with pytest.raises(GenerationParameterError):
        generate_scenario("bottleneck", 2, **opts)


def test_batch_round_trip_and_no_overwrite(tmp_path):
    out = tmp_path / "samples"
    args = (out, PARAMETRIC_TYPES, [12, 20], [42, 43], [101, 105])
    rows = batch(*args)
    assert len(rows) == len(json.loads((out / "manifest.json").read_text())) == 40
    for row in rows:
        path = out / row["file"]
        assert scenario_bytes(load_scenario(path)) == path.read_bytes()
    with pytest.raises(FileExistsError):
        batch(*args)


def test_paired():
    pairs = list(cases())
    assert len(pairs) == len({s.id for _, s in pairs}) == 54
    assert len({s.grid.rows for _, s in pairs}) == 6
    assert len({s.agents for _, s in pairs}) == 9


@pytest.mark.parametrize("length,doors,seed", list(product((1, 2, 3), (1, 2), range(5))))
def test_bound_and_optimality(length, doors, seed):
    s = generate_scenario("bottleneck", 2, width=7, height=5, map_seed=42, agent_seed=seed,
                          corridor_length=length, door_count=doors, wall_x=2)
    optimum, _ = solve_optimal(s)
    base = schedule(s, inf)
    assert base.length == length and base.lower_bound <= optimum
    r = run_scenario(s, "cbs", 2, dict(strategy="scheduled", heuristic="bfs"))
    assert r.soc == optimum and r.report.valid


def test_two_independent_channels_and_adjacent_rejection():
    agents = (Agent(0, (0, 0), (6, 0)), Agent(1, (6, 4), (0, 4)))
    s = Scenario("two", Grid.from_rows(["......."] + ["..###.."]*3 + ["......."]), agents)
    base = schedule(s, inf)
    assert base.lower_bound == 12 and base.entrances == {0: (2, 0), 1: (4, 4)}
    assert run_scenario(s, "cbs", 1, {"strategy": "scheduled"}).planner_result.info["source"] == "schedule"
    wide = Grid.from_rows([".......", "......."] + ["..###.."]*3)
    assert schedule(Scenario("wide", wide, agents), inf) is None


def test_odd_long_corridor_and_parallel_optimality():
    for length, doors in ((2, 2), (3, 1), (3, 2)):
        s = generate_scenario("bottleneck", 3, width=7, height=5, map_seed=17, agent_seed=40,
                              corridor_length=length, door_count=doors, wall_x=2)
        best = solve_optimal(s)[0]
        assert schedule(s, inf).lower_bound <= best
        assert run_scenario(s, "cbs", 3, dict(strategy="scheduled", heuristic="bfs")).soc == best


def test_archived_geometry_output(capsys):
    from pathlib import Path
    from scripts.audit_geometry import check, results

    root = Path(__file__).resolve().parents[1] / "docs/g-031"
    pairs = check(root / "kanit")
    assert len(pairs) == 54
    results(pairs)
    assert capsys.readouterr().out == (root / "sonuclar.md").read_text(encoding="utf-8")
