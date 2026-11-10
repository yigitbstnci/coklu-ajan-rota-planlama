"""A* sezgiselleri (G-003 Bölüm 3).

İkisi de kabul edilebilir (admissible) ve tutarlıdır (consistent); A*'ın
optimal yolu bulma garantisi korunur.

- ``manhattan``: |dx| + |dy|. Engelleri yok sayar; tablo gerektirmez.
- ``bfs``: Engelleri hesaba katan gerçek tek-ajan mesafesi. Her hedef için
  bir kez geriye doğru BFS ile hesaplanıp önbelleğe alınır. Hedefe erişilemeyen
  hücrelerde sonsuz döner; A* bu hücreleri hiç açmaz.
"""

from __future__ import annotations

import math
from typing import Callable

from mapf.core.grid import Cell, Grid

Heuristic = Callable[[Cell], float]

NAMES = ("manhattan", "bfs")


def manhattan(goal: Cell) -> Heuristic:
    gx, gy = goal
    return lambda cell: abs(cell[0] - gx) + abs(cell[1] - gy)


class HeuristicTable:
    """``goal -> sezgisel`` eşlemesi; BFS tabloları hedef başına bir kez hesaplanır."""

    def __init__(self, grid: Grid, kind: str = "manhattan"):
        if kind not in NAMES:
            raise ValueError(f"Bilinmeyen sezgisel: {kind!r}; seçenekler: {', '.join(NAMES)}")
        self.grid = grid
        self.kind = kind
        self._cache: dict[Cell, Heuristic] = {}

    def for_goal(self, goal: Cell) -> Heuristic:
        h = self._cache.get(goal)
        if h is None:
            if self.kind == "manhattan":
                h = manhattan(goal)
            else:
                dist = self.grid.bfs_distances(goal)  # harita yönsüz: hedeften BFS = hedefe mesafe
                h = lambda cell, d=dist: d.get(cell, math.inf)  # noqa: E731
            self._cache[goal] = h
        return h
