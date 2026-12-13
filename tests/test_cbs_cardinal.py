"""G-028: sınıflandırma, süre bütçesi, CLI ve bağımsız küçük örnekler."""
import json
from math import inf
from pathlib import Path

import pytest

from mapf import __main__ as cli
from mapf.core import load_scenario, status
from mapf.core.constraints import EdgeConstraint, VertexConstraint
from mapf.planners import cbs
from mapf.runner import run_scenario
from mapf.search.astar import BULUNDU, ZAMAN_ASIMI, SearchResult

ROOT = Path(__file__).resolve().parents[1] / "scenarios"


@pytest.mark.parametrize("ranks,expected", [([0, 1, 2], 2), ([0, 1, 1], 1), ([0, 0, 0], 0)])
def test_precedence_and_first_tie(ranks, expected):
    paths = {i: [(0, 0)] * 4 for i in range(2)}
    pairs = list(cbs._conflicts(paths, inf))[:3]

    def probe(agent, constraints):
        extra = agent < ranks[constraints[-1].t]
        return SearchResult(BULUNDU, [(0, 0)] * (4 + extra), 0, 0)

    pair, _, rank = cbs._select(cbs._Node(paths, {}, 6), pairs, probe, inf)
    assert rank == max(ranks)
    assert pair == pairs[expected]


def test_edge_departure_and_parked_vertex():
    a, b = (0, 0), (1, 0)
    paths = {0: [a, b], 1: [b, a, b]}
    assert list(cbs._conflicts(paths, inf)) == [
        (EdgeConstraint(0, a, b, 0), EdgeConstraint(1, b, a, 0)),
        (VertexConstraint(0, b, 2), VertexConstraint(1, b, 2)),
    ]


def test_timeout_inside_probe(monkeypatch):
    original = cbs.space_time_astar
    deadlines = []

    def bounded(*args, **kwargs):
        deadlines.append(kwargs["deadline"])
        if len(deadlines) == 3:
            return SearchResult(ZAMAN_ASIMI, None, 0, 0)
        return original(*args, **kwargs)

    monkeypatch.setattr(cbs, "space_time_astar", bounded)
    result = run_scenario(load_scenario(ROOT / "S-001.json"), "cbs", options={"strategy": "cardinal"})
    assert result.status == status.ZAMAN_ASIMI and result.soc is None
    assert len(deadlines) == 3 and len(set(deadlines)) == 1


def test_bypass_and_cache_do_not_change_optimum():
    s = load_scenario(ROOT / "generated/warehouse-a08-s11.json")
    results = [run_scenario(s, "cbs", options={"strategy": mode})
               for mode in ("first-cache", "cardinal", "cardinal-bypass")]
    assert all(r.soc == 160 and r.report.valid for r in results)
    cached, ranked, bypass = [r.planner_result for r in results]
    assert cached.stats["low_level_calls"] < 8 + 2 * cached.stats["high_level_nodes"]
    assert bypass.stats["high_level_nodes"] < ranked.stats["high_level_nodes"] < cached.stats["high_level_nodes"]
    assert bypass.info["bypass"] > 0
    assert ranked.info["cardinal"] > 0


def test_cli_strategy(tmp_path):
    path = tmp_path / "result.json"
    args = [str(ROOT / "S-003-cep.json"), "--cbs-strategy", "cardinal-bypass"]
    assert cli.main([*args, "--planner", "cbs", "--json", str(path)]) == 0
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["info"]["strategy"] == "cardinal-bypass" and data["soc"] == 11
    with pytest.raises(SystemExit) as error:
        cli.main([*args, "--planner", "pp"])
    assert error.value.code == 2
