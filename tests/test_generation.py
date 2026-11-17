"""G-018: deney haritası üreticisi ve scenarios/generated/ kümesinin testleri."""

from __future__ import annotations

import hashlib
import json
import random
from pathlib import Path

import pytest

from mapf.core import check_scenario, load_scenario
from mapf.generation import (
    AGENT_COUNTS,
    GENERATOR_VERSION,
    MAP_TYPES,
    SEEDS,
    GenerationError,
    GenerationParameterError,
    build_suite,
    check_suite,
    generate_scenario,
    scenario_bytes,
    write_suite,
)
from mapf.generation.generator import (
    bottleneck_layout,
    free_space_connected,
    obstacle_count,
    warehouse_layout,
    warehouse_shelves,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
GEN_DIR = REPO_ROOT / "scenarios" / "generated"
MANIFEST = GEN_DIR / "manifest.json"
COMBOS = [(m, n, s) for m in MAP_TYPES for n in AGENT_COUNTS for s in SEEDS]
MANIFEST_FIELDS = {
    "scenario_id",
    "path",
    "sha256",
    "map_type",
    "agent_count",
    "seed",
    "generator_version",
    "parameters",
    "actual_obstacle_ratio",
}


def _manifest() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


# ---- teslim edilen küme ve manifest -----------------------------------------


def test_manifest_sozlesmesi():
    m = _manifest()
    assert m["schema_version"] == 1
    rows = m["scenarios"]
    assert len(rows) == 27
    for row in rows:
        assert set(row) == MANIFEST_FIELDS
        assert row["generator_version"] == GENERATOR_VERSION
        assert row["map_type"] in ("random", "warehouse", "bottleneck")
        assert row["path"] == f"scenarios/generated/{row['scenario_id']}.json"


def test_27_ayri_birlesim_eksik_tekrar_yok():
    rows = _manifest()["scenarios"]
    combos = [(r["map_type"], r["agent_count"], r["seed"]) for r in rows]
    assert sorted(combos) == sorted(COMBOS)
    assert len({r["scenario_id"] for r in rows}) == 27
    assert len({r["path"] for r in rows}) == 27


def test_dizinde_yalnizca_manifestteki_dosyalar_var_pilotlar_ayri():
    listed = {r["path"] for r in _manifest()["scenarios"]}
    on_disk = {p.relative_to(REPO_ROOT).as_posix() for p in GEN_DIR.glob("*.json") if p != MANIFEST}
    assert on_disk == listed
    pilots = {p.stem for p in (REPO_ROOT / "scenarios").glob("*.json")}
    assert {"S-001", "S-001-K", "S-002-koridor", "S-003-cep"} <= pilots
    assert not pilots & {r["scenario_id"] for r in _manifest()["scenarios"]}


@pytest.mark.parametrize("row", _manifest()["scenarios"] if MANIFEST.exists() else [], ids=lambda r: r["scenario_id"])
def test_dosya_hash_ve_icerik_manifestle_uyumlu(row):
    path = REPO_ROOT / row["path"]
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == row["sha256"]
    assert b"\r\n" not in data
    scen = load_scenario(path)
    assert scen.id == row["scenario_id"] == path.stem
    assert scen.grid.width == 32 and scen.grid.height == 32
    assert len(scen.agents) == row["agent_count"]
    assert check_scenario(scen) == []
    gen = scen.generator
    assert gen["map_type"] == row["map_type"]
    assert gen["seed"] == row["seed"]
    assert gen["version"] == row["generator_version"]
    assert gen["parameters"] == row["parameters"]
    obstacles = 32 * 32 - scen.grid.num_free()
    assert gen["obstacle_cells"] == obstacles
    assert row["actual_obstacle_ratio"] == obstacles / 1024


def test_diskteki_kume_yeniden_uretimle_bayt_bayt_ayni():
    assert check_suite(REPO_ROOT) == []


# ---- tekrar üretilebilirlik -------------------------------------------------


def test_iki_uretim_ayni_icerik_ve_hash(tmp_path):
    a = write_suite(tmp_path / "a")
    b = write_suite(tmp_path / "b")
    assert a == b
    for rel in a:
        assert (tmp_path / "a" / rel).read_bytes() == (tmp_path / "b" / rel).read_bytes()


def test_global_rastgele_duruma_bagli_degil():
    random.seed(1)
    first = scenario_bytes(generate_scenario("random", 4, 11))
    random.seed(999)
    random.random()
    second = scenario_bytes(generate_scenario("random", 4, 11))
    assert first == second


def test_saat_bilgisi_yok():
    for rel, data in build_suite().items():
        text = data.decode("utf-8").lower()
        for key in ("timestamp", "created", "date", "time\""):
            assert key not in text, rel


def test_farkli_tohum_farkli_senaryo():
    assert generate_scenario("random", 2, 11).to_dict() != generate_scenario("random", 2, 22).to_dict()
    assert generate_scenario("warehouse", 2, 11).agents != generate_scenario("warehouse", 2, 22).agents


def test_ayni_tohumda_rastgele_harita_ajan_sayisindan_bagimsiz():
    grids = {generate_scenario("random", n, 22).grid for n in AGENT_COUNTS}
    assert len(grids) == 1


# ---- harita geometrisi ------------------------------------------------------


def test_obstacle_count_yuvarlama():
    assert obstacle_count(1024, 0.2) == 205  # 204.8 → 205
    assert obstacle_count(10, 0.25) == 3  # 2.5 → 3 (yarım yukarı)
    assert obstacle_count(10, 0.24) == 2
    assert obstacle_count(100, 0.0) == 0


@pytest.mark.parametrize("seed", SEEDS)
def test_random_tam_engel_sayisi_ve_bagli(seed):
    scen = generate_scenario("random", 2, seed)
    obstacles = 1024 - scen.grid.num_free()
    assert obstacles == 205
    assert scen.generator["parameters"]["obstacle_ratio"] == 0.2
    assert scen.generator["actual_obstacle_ratio"] == 205 / 1024
    assert free_space_connected(scen.grid)
    assert 1 <= scen.generator["map_attempts"] <= scen.generator["parameters"]["max_attempts"]


def test_warehouse_raf_ve_koridor_geometrisi():
    scen = generate_scenario("warehouse", 2, 11)
    grid = scen.grid
    lay = warehouse_layout(32, 32)
    assert lay == {
        "shelf_columns": 10,
        "shelf_rows": 4,
        "margin_left": 1,
        "margin_right": 2,
        "margin_top": 2,
        "margin_bottom": 3,
    }
    shelves = warehouse_shelves(32, 32)
    shelf_cells = {(x0 + dx, y0 + dy) for x0, y0 in shelves for dx in range(2) for dy in range(6)}
    assert len(shelf_cells) == 40 * 12
    blocked = {(x, y) for y in range(32) for x in range(32) if not grid.is_free((x, y))}
    assert blocked == shelf_cells
    # Raflar arası 1 hücre koridor: yatay ve dikey komşu raflar arasında tam 1 boş hücre.
    xs = sorted({x for x, _ in shelves})
    ys = sorted({y for _, y in shelves})
    assert all(b - a == 3 for a, b in zip(xs, xs[1:]))
    assert all(b - a == 7 for a, b in zip(ys, ys[1:]))
    # Çevre koridoru en az 1 hücre.
    for x in range(32):
        assert grid.is_free((x, 0)) and grid.is_free((x, 31))
    for y in range(32):
        assert grid.is_free((0, y)) and grid.is_free((31, y))
    assert free_space_connected(grid)
    assert scen.generator["actual_obstacle_ratio"] == 480 / 1024


def test_bottleneck_tek_kapi_ve_cepsiz():
    scen = generate_scenario("bottleneck", 8, 11)
    grid = scen.grid
    lay = bottleneck_layout(32, 32)
    wall_x, door_y = lay["wall_x"], lay["door_y"]
    assert (wall_x, door_y, lay["pocket_count"]) == (16, 16, 0)
    wall_free = [y for y in range(32) if grid.is_free((wall_x, y))]
    assert wall_free == [door_y]
    # Duvar dışındaki her hücre serbest: odalarda cep veya ek engel yok.
    for y in range(32):
        for x in range(32):
            if x != wall_x:
                assert grid.is_free((x, y))
    # Kapı kapatılınca odalar ayrılır: tek geçit.
    rows = [list(r) for r in grid.rows]
    rows[door_y][wall_x] = "#"
    from mapf.core import Grid

    closed = Grid.from_rows(["".join(r) for r in rows])
    assert (wall_x + 1, 0) not in closed.bfs_distances((0, 0))


@pytest.mark.parametrize("n", AGENT_COUNTS)
@pytest.mark.parametrize("seed", SEEDS)
def test_bottleneck_hedefler_karsi_tarafta(n, seed):
    scen = generate_scenario("bottleneck", n, seed)
    wall_x = scen.generator["parameters"]["wall_x"]
    for a in scen.agents:
        assert a.start[0] != wall_x and a.goal[0] != wall_x
        assert (a.start[0] < wall_x) != (a.goal[0] < wall_x)
        assert (a.start[0] < wall_x) == (a.id % 2 == 0)


@pytest.mark.parametrize("map_type,n,seed", COMBOS)
def test_baslangic_hedef_secim_kurallari(map_type, n, seed):
    scen = generate_scenario(map_type, n, seed)
    starts = [a.start for a in scen.agents]
    goals = [a.goal for a in scen.agents]
    assert len(set(starts)) == n and len(set(goals)) == n
    assert not set(starts) & set(goals)
    assert all(scen.grid.is_free(c) for c in starts + goals)
    assert [a.id for a in scen.agents] == list(range(n))
    assert check_scenario(scen) == []


# ---- geçersiz parametre ve deneme sınırı ------------------------------------


@pytest.mark.parametrize(
    "kwargs",
    [
        {"map_type": "maze", "agent_count": 2, "seed": 11},
        {"map_type": "random", "agent_count": 0, "seed": 11},
        {"map_type": "random", "agent_count": True, "seed": 11},
        {"map_type": "random", "agent_count": 2.0, "seed": 11},
        {"map_type": "random", "agent_count": 2, "seed": -1},
        {"map_type": "random", "agent_count": 2, "seed": "11"},
        {"map_type": "random", "agent_count": 2, "seed": 11, "max_attempts": 0},
        {"map_type": "random", "agent_count": 2, "seed": 11, "obstacle_ratio": 1.0},
        {"map_type": "random", "agent_count": 2, "seed": 11, "obstacle_ratio": -0.1},
        {"map_type": "warehouse", "agent_count": 2, "seed": 11, "width": 3, "height": 3},
        {"map_type": "bottleneck", "agent_count": 2, "seed": 11, "width": 2},
    ],
)
def test_gecersiz_parametre(kwargs):
    with pytest.raises(GenerationParameterError):
        generate_scenario(**kwargs)


def test_deneme_siniri_asilinca_acik_hata():
    # %45 engelde bağlı alan pratikte çıkmaz; sınır döngüyü kesmeli.
    with pytest.raises(GenerationError, match="3 denemede"):
        generate_scenario("random", 2, 11, obstacle_ratio=0.45, max_attempts=3)


def test_tek_deneme_sinirinda_basarisiz_tohum_gizlenmez():
    # s11 ilk denemede bağlı çıkmıyor (kayıtlı map_attempts > 1): sınır 1 iken hata vermeli.
    attempts = generate_scenario("random", 2, 11).generator["map_attempts"]
    assert attempts > 1
    with pytest.raises(GenerationError):
        generate_scenario("random", 2, 11, max_attempts=1)


def test_cok_fazla_ajan_acik_hata():
    with pytest.raises(GenerationError):
        generate_scenario("random", 200, 11, width=8, height=8)
    with pytest.raises(GenerationError):
        generate_scenario("bottleneck", 20, 11, width=5, height=4)
