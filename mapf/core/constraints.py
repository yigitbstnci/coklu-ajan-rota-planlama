"""Kısıtlar, rezervasyonlar ve ortak ConstraintTable arayüzü (G-003 Bölüm 2).

Uzay-zaman A* kısıtları yalnızca ``ConstraintTable`` arayüzü üzerinden sorgular.
Hem PP'nin rezervasyon tablosu (``ReservationTable``) hem de CBS'nin bir ajana
ait kısıt kümesi (``AgentConstraints``) bu arayüzü uygular; böylece iki yöntem
aynı A*'ı paylaşır.

Kenar anlamı: ``is_edge_blocked(u, v, t)`` = sorgulanan ajan ``t -> t+1``
adımında ``u``'dan ``v``'ye GEÇEMEZ.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable, Protocol, Sequence

from mapf.core.grid import Cell

INF = math.inf


@dataclass(frozen=True)
class VertexConstraint:
    """``agent``, ``t`` anında ``cell``'de olamaz."""

    agent: int
    cell: Cell
    t: int


@dataclass(frozen=True)
class EdgeConstraint:
    """``agent``, ``t -> t+1`` adımında ``from_cell``'den ``to_cell``'e geçemez."""

    agent: int
    from_cell: Cell
    to_cell: Cell
    t: int


class ConstraintTable(Protocol):
    def is_vertex_blocked(self, cell: Cell, t: int) -> bool: ...

    def is_edge_blocked(self, from_cell: Cell, to_cell: Cell, t: int) -> bool: ...

    def last_block_time(self, cell: Cell) -> float:
        """``cell``'e konmuş son kısıtın zamanı; yoksa -1, kalıcıysa INF (G-002 R8)."""
        ...

    def max_time(self) -> int:
        """Tablodaki en büyük zaman; arama ufku hesabı için (G-002 R13)."""
        ...


class EmptyConstraints:
    """Hiç kısıt yok (tek ajan, CBS kök düğümü)."""

    def is_vertex_blocked(self, cell: Cell, t: int) -> bool:
        return False

    def is_edge_blocked(self, from_cell: Cell, to_cell: Cell, t: int) -> bool:
        return False

    def last_block_time(self, cell: Cell) -> float:
        return -1

    def max_time(self) -> int:
        return 0


EMPTY = EmptyConstraints()


class AgentConstraints:
    """Tek bir ajana ait CBS kısıtları."""

    def __init__(self, agent: int, constraints: Iterable[VertexConstraint | EdgeConstraint] = ()):
        self.agent = agent
        self._vertex: set[tuple[Cell, int]] = set()
        self._edge: set[tuple[Cell, Cell, int]] = set()
        self._last: dict[Cell, int] = {}
        self._max = 0
        for c in constraints:
            self.add(c)

    def add(self, c: VertexConstraint | EdgeConstraint) -> None:
        if c.agent != self.agent:
            return  # başka ajanın kısıtı bu ajanı bağlamaz
        if isinstance(c, VertexConstraint):
            self._vertex.add((c.cell, c.t))
            self._last[c.cell] = max(self._last.get(c.cell, -1), c.t)
            self._max = max(self._max, c.t)
        else:
            self._edge.add((c.from_cell, c.to_cell, c.t))
            self._max = max(self._max, c.t + 1)

    def is_vertex_blocked(self, cell: Cell, t: int) -> bool:
        return (cell, t) in self._vertex

    def is_edge_blocked(self, from_cell: Cell, to_cell: Cell, t: int) -> bool:
        return (from_cell, to_cell, t) in self._edge

    def last_block_time(self, cell: Cell) -> float:
        return self._last.get(cell, -1)

    def max_time(self) -> int:
        return self._max


class ReservationTable:
    """PP rezervasyon tablosu: daha önce planlanan ajanların rotaları.

    Bir rota eklendiğinde:
    - her ``(path[t], t)`` düğümü rezerve edilir;
    - her ``u -> v`` hareketi için ters yön ``v -> u`` aynı adımda yasaklanır
      (yer değiştirme çatışması);
    - ajan rotası bittikten sonra hedefinde kalır: hedef hücre ``len(path)-1``
      anından itibaren kalıcı olarak dolu sayılır (G-002 R6).
    """

    def __init__(self) -> None:
        self._vertex: set[tuple[Cell, int]] = set()
        self._edge: set[tuple[Cell, Cell, int]] = set()
        self._last: dict[Cell, int] = {}
        self._park: dict[Cell, int] = {}
        self._max = 0

    def add_path(self, path: Sequence[Cell]) -> None:
        for t, cell in enumerate(path):
            self._vertex.add((cell, t))
            self._last[cell] = max(self._last.get(cell, -1), t)
        for t in range(len(path) - 1):
            u, v = path[t], path[t + 1]
            if u != v:
                self._edge.add((v, u, t))
        goal, t_park = path[-1], len(path) - 1
        self._park[goal] = min(self._park.get(goal, t_park), t_park)
        self._max = max(self._max, t_park)

    def is_vertex_blocked(self, cell: Cell, t: int) -> bool:
        park = self._park.get(cell)
        return (park is not None and t >= park) or (cell, t) in self._vertex

    def is_edge_blocked(self, from_cell: Cell, to_cell: Cell, t: int) -> bool:
        return (from_cell, to_cell, t) in self._edge

    def last_block_time(self, cell: Cell) -> float:
        if cell in self._park:
            return INF
        return self._last.get(cell, -1)

    def max_time(self) -> int:
        return self._max
