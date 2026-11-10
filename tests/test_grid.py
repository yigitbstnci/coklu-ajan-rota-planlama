import pytest

from mapf.core import MOVES, Grid, GridFormatError

S001_ROWS = [".....", ".#.#.", ".....", ".#.#.", "....."]


@pytest.fixture
def s001_grid():
    return Grid.from_rows(S001_ROWS)


def test_boyut_satirlardan_cikarilir(s001_grid):
    assert (s001_grid.width, s001_grid.height) == (5, 5)


def test_koordinat_x_sutun_y_satir():
    # 3 genişlik, 2 yükseklik; tek engel (2, 0): x=2, y=0
    grid = Grid.from_rows(["..#", "..."])
    assert not grid.is_free((2, 0))
    assert grid.is_free((0, 2)) is False  # y=2 harita dışında
    assert grid.is_free((2, 1))


def test_engel_ve_sinir(s001_grid):
    assert not s001_grid.is_free((1, 1))
    assert not s001_grid.is_free((3, 3))
    assert s001_grid.is_free((2, 2))
    for cell in [(-1, 0), (0, -1), (5, 0), (0, 5)]:
        assert not s001_grid.in_bounds(cell)
        assert not s001_grid.is_free(cell)


def test_komsular_engel_ve_sinir_disini_atlar(s001_grid):
    assert sorted(s001_grid.neighbors((0, 0))) == [(0, 1), (1, 0)]
    # (2, 1) sol ve sağı engel: yalnızca yukarı ve aşağı
    assert sorted(s001_grid.neighbors((2, 1))) == [(2, 0), (2, 2)]
    assert len(s001_grid.neighbors((2, 2))) == 4


def test_hareketler_bekleme_dahil_bes_tane():
    assert len(MOVES) == 5
    assert MOVES[0] == (0, 0)
    assert all(abs(dx) + abs(dy) <= 1 for dx, dy in MOVES)


def test_serbest_hucre_sayisi(s001_grid):
    assert s001_grid.num_free() == 21
    assert len(list(s001_grid.free_cells())) == 21


def test_bfs_mesafeleri(s001_grid):
    dist = s001_grid.bfs_distances((0, 2))
    assert dist[(4, 2)] == 4
    assert dist[(0, 2)] == 0
    assert (1, 1) not in dist  # engel


def test_bfs_engelden_baslarsa_bos(s001_grid):
    assert s001_grid.bfs_distances((1, 1)) == {}


@pytest.mark.parametrize(
    "rows",
    [
        [".....", "...."],  # satır uzunlukları farklı
        ["..x.."],  # geçersiz karakter
    ],
)
def test_hatali_harita_reddedilir(rows):
    with pytest.raises(GridFormatError):
        Grid.from_rows(rows)


def test_height_ile_satir_sayisi_uyusmazsa_hata():
    with pytest.raises(GridFormatError):
        Grid(width=2, height=3, rows=("..", ".."))


def test_cizim_isaretleri_yerlestirir(s001_grid):
    text = s001_grid.render({(0, 2): "A", (2, 0): "B"})
    lines = text.splitlines()
    assert lines[0] == "..B.."
    assert lines[2] == "A...."
    assert lines[1] == ".#.#."
