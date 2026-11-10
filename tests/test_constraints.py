import math

from mapf.core.constraints import (
    EMPTY,
    AgentConstraints,
    EdgeConstraint,
    ReservationTable,
    VertexConstraint,
)


def test_bos_tablo():
    assert not EMPTY.is_vertex_blocked((0, 0), 3)
    assert not EMPTY.is_edge_blocked((0, 0), (1, 0), 3)
    assert EMPTY.last_block_time((0, 0)) == -1
    assert EMPTY.max_time() == 0


def test_ajan_kisitlari_yalnizca_kendi_ajanini_baglar():
    table = AgentConstraints(0, [VertexConstraint(0, (2, 2), 2), VertexConstraint(1, (3, 3), 5)])
    assert table.is_vertex_blocked((2, 2), 2)
    assert not table.is_vertex_blocked((2, 2), 3)
    assert not table.is_vertex_blocked((3, 3), 5)  # ajan 1'in kısıtı
    assert table.max_time() == 2


def test_ajan_kenar_kisiti_yonlu():
    table = AgentConstraints(0, [EdgeConstraint(0, (1, 2), (2, 2), 1)])
    assert table.is_edge_blocked((1, 2), (2, 2), 1)
    assert not table.is_edge_blocked((2, 2), (1, 2), 1)
    assert not table.is_edge_blocked((1, 2), (2, 2), 2)
    assert table.max_time() == 2


def test_ajan_son_kisit_zamani():
    table = AgentConstraints(0, [VertexConstraint(0, (4, 2), 3), VertexConstraint(0, (4, 2), 7)])
    assert table.last_block_time((4, 2)) == 7
    assert table.last_block_time((0, 0)) == -1


def test_rezervasyon_dugumler_ve_ters_kenar():
    table = ReservationTable()
    table.add_path([(0, 2), (1, 2), (2, 2)])
    assert table.is_vertex_blocked((1, 2), 1)
    assert not table.is_vertex_blocked((1, 2), 2)
    # Rezerve ajan t=0->1'de (0,2)->(1,2) gitti: diğerleri aynı adımda (1,2)->(0,2) gidemez.
    assert table.is_edge_blocked((1, 2), (0, 2), 0)
    assert not table.is_edge_blocked((0, 2), (1, 2), 0)  # takip serbest


def test_rezervasyon_hedefte_kalici():
    table = ReservationTable()
    table.add_path([(0, 0), (1, 0)])
    assert not table.is_vertex_blocked((1, 0), 0)
    assert table.is_vertex_blocked((1, 0), 1)
    assert table.is_vertex_blocked((1, 0), 1000)
    assert table.last_block_time((1, 0)) == math.inf
    assert table.last_block_time((0, 0)) == 0
    assert table.max_time() == 1


def test_beklemeler_kenar_yasagi_uretmez():
    table = ReservationTable()
    table.add_path([(0, 0), (0, 0), (1, 0)])
    assert not table.is_edge_blocked((0, 0), (0, 0), 0)
    assert table.is_edge_blocked((1, 0), (0, 0), 1)
