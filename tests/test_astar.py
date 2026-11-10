import random
import time
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

import pytest

from mapf.core import Grid, load_scenario
from mapf.core.constraints import AgentConstraints, EdgeConstraint, ReservationTable, VertexConstraint
from mapf.core.grid import MOVES
from mapf.search.astar import BULUNDU, YOL_YOK, ZAMAN_ASIMI, space_time_astar
from mapf.search.heuristics import HeuristicTable
from mapf.validate import validate

ROOT = Path(__file__).resolve().parent.parent
S001_ROWS = (".....", ".#.#.", ".....", ".#.#.", ".....")


@pytest.fixture
def grid():
    return Grid.from_rows(S001_ROWS)


def follows_constraints(path, table):
    for t, cell in enumerate(path):
        if table.is_vertex_blocked(cell, t):
            return False
    for t in range(len(path) - 1):
        if path[t] != path[t + 1] and table.is_edge_blocked(path[t], path[t + 1], t):
            return False
    return True


# ---- temel davranış -----------------------------------------------------------


def test_s001_a_ajani_tek_basina(grid):
    res = space_time_astar(grid, (0, 2), (4, 2))
    assert res.status == BULUNDU
    assert res.path == [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)]
    assert res.cost == 4


def test_tek_ajan_plani_dogrulayicidan_gecer():
    scen = load_scenario(ROOT / "scenarios" / "S-001.json")
    a = scen.agents[0]
    path = space_time_astar(scen.grid, a.start, a.goal).path
    one = replace(scen, agents=(a,))
    report = validate(one, {0: path})
    assert report.valid and report.soc == 4


def test_baslangic_hedefse_tek_hucre(grid):
    res = space_time_astar(grid, (2, 2), (2, 2))
    assert res.status == BULUNDU and res.path == [(2, 2)] and res.cost == 0


def test_dugum_kisiti_beklemeye_zorlar(grid):
    # S-001'deki CBS kısıtı: A, t=2'de (2,2)'de olamaz -> maliyet 5.
    table = AgentConstraints(0, [VertexConstraint(0, (2, 2), 2)])
    res = space_time_astar(grid, (0, 2), (4, 2), table)
    assert res.status == BULUNDU and res.cost == 5
    assert follows_constraints(res.path, table)


def test_kenar_kisiti(grid):
    table = AgentConstraints(0, [EdgeConstraint(0, (1, 2), (2, 2), 1)])
    res = space_time_astar(grid, (0, 2), (4, 2), table)
    assert res.status == BULUNDU and res.cost == 5
    assert follows_constraints(res.path, table)


def test_hedefe_konmus_ileri_zamanli_kisit_R8(grid):
    # Hedefe t=6'da kısıt var: A t=4'te varıp kalamaz, t>6'da varmalı.
    table = AgentConstraints(0, [VertexConstraint(0, (4, 2), 6)])
    assert space_time_astar(grid, (0, 2), (4, 2), table, t_max=6).status == YOL_YOK
    res = space_time_astar(grid, (0, 2), (4, 2), table, t_max=7)
    assert res.status == BULUNDU
    assert res.cost == 7
    assert res.path[6] != (4, 2)
    assert follows_constraints(res.path, table)


def test_hedefte_baslayan_ajan_ileri_zamanli_kisitta_ayrilip_doner():
    g = Grid.from_rows([".."])
    table = AgentConstraints(0, [VertexConstraint(0, (0, 0), 1)])
    res = space_time_astar(g, (0, 0), (0, 0), table)
    assert res.status == BULUNDU
    assert res.path == [(0, 0), (1, 0), (0, 0)]
    assert res.cost == 2


def test_kalici_kapali_hedef_hemen_yol_yok(grid):
    table = ReservationTable()
    table.add_path([(4, 0), (4, 1), (4, 2)])  # biri (4,2)'de park ediyor
    res = space_time_astar(grid, (0, 2), (4, 2), table)
    assert res.status == YOL_YOK and res.expanded == 0


def test_erisilemez_hedef_yol_yok():
    g = Grid.from_rows(("..#.", "..#."))
    res = space_time_astar(g, (0, 0), (3, 0))
    assert res.status == YOL_YOK


def test_ufuk_cok_kisaysa_yol_yok(grid):
    assert space_time_astar(grid, (0, 2), (4, 2), t_max=3).status == YOL_YOK
    assert space_time_astar(grid, (0, 2), (4, 2), t_max=4).status == BULUNDU


def test_gecmis_sure_siniri_kisa_rotada_zaman_asimi():
    g = Grid.from_rows([".."])
    res = space_time_astar(g, (0, 0), (1, 0), deadline=time.perf_counter() - 1)
    assert res.status == ZAMAN_ASIMI and res.path is None
    assert (res.expanded, res.generated) == (0, 0)


def test_sure_sinirina_ulasildiginda_kuyruktaki_hedef_dondurulmez(monkeypatch):
    ticks = iter((0.0, 0.0, 1.0))
    clock = SimpleNamespace(perf_counter=lambda: next(ticks))
    monkeypatch.setattr("mapf.search.astar.time", clock)
    g = Grid.from_rows([".."])
    res = space_time_astar(g, (0, 0), (1, 0), deadline=1.0)
    assert res.status == ZAMAN_ASIMI and res.path is None
    assert (res.expanded, res.generated) == (1, 3)


def test_sayaclar_ufuk_ve_hedef_dugumunu_ayirir():
    g = Grid.from_rows([".."])
    cutoff = space_time_astar(g, (0, 0), (1, 0), t_max=0)
    assert cutoff.status == YOL_YOK
    assert (cutoff.expanded, cutoff.generated) == (0, 1)
    found = space_time_astar(g, (0, 0), (1, 0), t_max=1)
    assert found.status == BULUNDU
    assert (found.expanded, found.generated) == (1, 3)


def test_bfs_sezgiseli_ayni_maliyet_daha_az_dugum():
    # Duvarın arkasındaki hedef: Manhattan yanılır, BFS gerçek mesafeyi bilir.
    rows = (
        ".........",
        ".#######.",
        ".#.....#.",
        ".#.###.#.",
        ".#.#...#.",
        ".#.#####.",
        ".........",
    )
    g = Grid.from_rows(rows)
    start, goal = (4, 4), (0, 0)
    man = space_time_astar(g, start, goal, heuristic=HeuristicTable(g, "manhattan").for_goal(goal))
    bfs = space_time_astar(g, start, goal, heuristic=HeuristicTable(g, "bfs").for_goal(goal))
    assert man.status == bfs.status == BULUNDU
    assert man.cost == bfs.cost == g.bfs_distances(start)[goal]
    assert bfs.expanded < man.expanded


def test_bilinmeyen_sezgisel():
    with pytest.raises(ValueError):
        HeuristicTable(Grid.from_rows(["."]), "oklid")


# ---- bağımsız karşılaştırma ------------------------------------------------------


def layered_bfs(grid, start, goal, table, t_max):
    """A*'tan bağımsız, basit zaman katmanlı BFS: en erken geçerli varış zamanı."""
    if table.is_vertex_blocked(start, 0):
        return None
    last = table.last_block_time(goal)
    layer = {start}
    for t in range(t_max + 1):
        if goal in layer and t > last:
            return t
        nxt_layer = set()
        for cell in layer:
            for dx, dy in MOVES:
                nxt = (cell[0] + dx, cell[1] + dy)
                if (grid.is_free(nxt) and not table.is_vertex_blocked(nxt, t + 1)
                        and not (nxt != cell and table.is_edge_blocked(cell, nxt, t))):
                    nxt_layer.add(nxt)
        layer = nxt_layer
        if not layer:
            return None
    return None


@pytest.mark.parametrize("seed", range(300))
def test_rastgele_haritalarda_bfs_ile_ayni_sonuc(seed):
    rng = random.Random(seed)
    w, h = rng.randint(3, 8), rng.randint(3, 8)
    rows = ["".join("#" if rng.random() < 0.25 else "." for _ in range(w)) for _ in range(h)]
    g = Grid.from_rows(rows)
    free = list(g.free_cells())
    if len(free) < 2:
        return
    start, goal = rng.sample(free, 2)
    cons = []
    for _ in range(rng.randint(0, 12)):
        t = rng.randint(1, 12)
        cell = rng.choice(free)
        if rng.random() < 0.7:
            cons.append(VertexConstraint(0, cell, t))
        else:
            nbrs = g.neighbors(cell)
            if nbrs:
                cons.append(EdgeConstraint(0, cell, rng.choice(nbrs), t))
    table = AgentConstraints(0, cons)
    t_max = table.max_time() + g.num_free()

    expected = layered_bfs(g, start, goal, table, t_max)
    for kind in ("manhattan", "bfs"):
        res = space_time_astar(g, start, goal, table, HeuristicTable(g, kind).for_goal(goal), t_max)
        if expected is None:
            assert res.status == YOL_YOK, (seed, kind)
        else:
            assert res.status == BULUNDU, (seed, kind)
            assert res.cost == expected, (seed, kind)
            assert res.path[0] == start and res.path[-1] == goal
            assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) <= 1 for a, b in zip(res.path, res.path[1:]))
            assert all(g.is_free(c) for c in res.path)
            assert follows_constraints(res.path, table)
            assert res.cost > table.last_block_time(goal)
