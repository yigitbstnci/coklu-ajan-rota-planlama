"""Uzay-zaman A* (G-003 Bölüm 3, G-002 R8 ve R13).

Durum ``(cell, t)``. Her eylem (bekleme dahil) 1 maliyetlidir, bu yüzden
``g = t``. Bir duruma her zaman aynı ``g`` ile ulaşılır; kapalı küme yeterlidir.

Hedef testi (R8): ``cell == goal`` ve ``t > constraints.last_block_time(goal)``.
Yani ajan, hedefine konmuş son kısıttan sonra varmalıdır; aksi halde orada
kalamaz. Kalıcı olarak kapalı bir hedef (INF) için arama hiç başlamaz.

Arama ufku (R13): ``t > t_max`` olan düğümler üretilmez. Varsayılan
``t_max = constraints.max_time() + serbest hücre sayısı``. ``max_time``'dan sonra
ortam statiktir ve statik bir ızgarada erişilebilir her hedefe serbest hücre
sayısından fazla adım gerekmez; bu yüzden ufuk var olan bir çözümü kaçırmaz.

Eşitlik bozma: aynı ``f``'de daha büyük ``g`` (hedefe daha yakın) önce; sonra
ekleme sırası. Sonuç deterministiktir.
"""

from __future__ import annotations

import heapq
import itertools
import math
import time
from dataclasses import dataclass

from mapf.core.constraints import EMPTY, ConstraintTable
from mapf.core.grid import MOVES, Cell, Grid
from mapf.search.heuristics import Heuristic, manhattan

BULUNDU = "BULUNDU"
YOL_YOK = "YOL_YOK"  # ufuk içinde açık liste tükendi; çözümsüzlük kanıtı değildir
ZAMAN_ASIMI = "ZAMAN_ASIMI"

@dataclass(frozen=True)
class SearchResult:
    status: str
    path: list[Cell] | None
    expanded: int  # ardılları aranan düğüm sayısı (hedef ve ufuk kesimleri hariç)
    generated: int  # açık listeye eklenen düğüm sayısı (başlangıç dahil)

    @property
    def cost(self) -> int | None:
        return None if self.path is None else len(self.path) - 1


def default_t_max(grid: Grid, constraints: ConstraintTable) -> int:
    return constraints.max_time() + grid.num_free()


def space_time_astar(
    grid: Grid,
    start: Cell,
    goal: Cell,
    constraints: ConstraintTable = EMPTY,
    heuristic: Heuristic | None = None,
    t_max: int | None = None,
    deadline: float | None = None,
) -> SearchResult:
    """Tek ajan için kısıtlara uyan en erken varış rotasını bulur.

    ``deadline`` bir ``time.perf_counter()`` değeridir; ulaşılırsa ZAMAN_ASIMI.
    """
    if deadline is not None and time.perf_counter() >= deadline:
        return SearchResult(ZAMAN_ASIMI, None, 0, 0)

    h = heuristic or manhattan(goal)
    if t_max is None:
        t_max = default_t_max(grid, constraints)

    goal_free_after = constraints.last_block_time(goal)
    if (
        not grid.is_free(start)
        or not grid.is_free(goal)
        or goal_free_after == math.inf
        or constraints.is_vertex_blocked(start, 0)
        or h(start) == math.inf
    ):
        return SearchResult(YOL_YOK, None, 0, 0)

    tie = itertools.count()
    start_state = (start, 0)
    open_heap = [(h(start), 0, next(tie), start_state)]
    parent: dict[tuple[Cell, int], tuple[Cell, int] | None] = {start_state: None}
    closed: set[tuple[Cell, int]] = set()
    expanded = 0
    generated = 1

    while True:
        if deadline is not None and time.perf_counter() >= deadline:
            return SearchResult(ZAMAN_ASIMI, None, expanded, generated)
        if not open_heap:
            return SearchResult(YOL_YOK, None, expanded, generated)

        _, _, _, state = heapq.heappop(open_heap)
        if state in closed:
            continue
        cell, t = state

        if cell == goal and t > goal_free_after:
            return SearchResult(BULUNDU, _reconstruct(parent, state), expanded, generated)

        nt = t + 1
        if nt > t_max:
            continue
        closed.add(state)
        expanded += 1
        for dx, dy in MOVES:
            nxt = (cell[0] + dx, cell[1] + dy)
            if not grid.is_free(nxt):
                continue
            if constraints.is_vertex_blocked(nxt, nt):
                continue
            if nxt != cell and constraints.is_edge_blocked(cell, nxt, t):
                continue
            new_state = (nxt, nt)
            if new_state in closed or new_state in parent:
                continue
            hn = h(nxt)
            if hn == math.inf:
                continue
            parent[new_state] = state
            # Öncelik: f, sonra -g (büyük g önce), sonra ekleme sırası.
            heapq.heappush(open_heap, (nt + hn, -nt, next(tie), new_state))
            generated += 1


def _reconstruct(parent, state) -> list[Cell]:
    path = []
    while state is not None:
        path.append(state[0])
        state = parent[state]
    path.reverse()
    return path
