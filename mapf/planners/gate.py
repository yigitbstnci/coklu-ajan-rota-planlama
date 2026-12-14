"""G-030. Tek kapı gevşetmesi ve sabit maliyetli yol araması."""
from __future__ import annotations

import time
from dataclasses import dataclass
from functools import lru_cache

from mapf.core.constraints import AgentConstraints
from mapf.core.grid import Cell, Grid
from mapf.core.scenario import Agent, Scenario
from mapf.search.astar import BULUNDU, YOL_YOK, ZAMAN_ASIMI, SearchResult


@dataclass(frozen=True)
class Schedule:
    gate: Cell
    slots: dict[int, int]
    lower_bound: int


def distance(a: Cell, b: Cell) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def schedule(scenario: Scenario, deadline: float) -> Schedule | None:
    """Yalnız iki açık odayı ayıran tek delikli dikey duvarı kabul et."""
    grid = scenario.grid
    # Özyineleme derinliğini ve DP durum sayısını sınırla.
    if not (1 <= len(scenario.agents) <= 32 and 2 <= grid.height <= 64 and 3 <= grid.width <= 64):
        return None
    walls = [(x, y) for y, row in enumerate(grid.rows) for x, c in enumerate(row) if c == "#"]
    if len(walls) != grid.height - 1:
        return None
    x = walls[0][0]
    if x in (0, grid.width - 1) or any(col != x for col, _ in walls):
        return None
    gate = (x, next(y for y, row in enumerate(grid.rows) if row[x] == "."))
    queues = ([], [])
    tail = 0
    for a in scenario.agents:
        if (a.start[0] - x) * (a.goal[0] - x) >= 0:
            return None
        queues[int(a.start[0] > x)].append((distance(a.start, gate), a.id))
        tail += distance(gate, a.goal)
    for q in queues:
        q.sort()

    @lru_cache(maxsize=None)
    def best(i: int, j: int, last: int, t: int):
        if time.perf_counter() >= deadline:
            raise TimeoutError
        choices = []
        for direction, k in enumerate((i, j)):
            if k == len(queues[direction]):
                continue
            release, agent = queues[direction][k]
            gap = 0 if last == -1 else (1 if last == direction else 3)
            slot = max(release, t + gap)
            cost, rest = best(i + (direction == 0), j + (direction == 1), direction, slot)
            choices.append((slot + cost, ((slot, agent),) + rest))
        return min(choices) if choices else (0, ())

    try:
        cost, entries = best(0, 0, -1, 0)
        return Schedule(gate, {agent: t for t, agent in entries}, cost + tail)
    finally:
        best.cache_clear()


def assignments(scenario: Scenario, base: Schedule):
    """Aynı yönde, iki ajanın da yetişebildiği zamanları değiş tokuş et."""
    yield base
    agents = sorted(scenario.agents, key=lambda a: base.slots[a.id])
    for i, a in enumerate(agents):
        for b in agents[i + 1:]:
            if (a.start[0] < base.gate[0]) != (b.start[0] < base.gate[0]):
                continue
            if distance(b.start, base.gate) <= base.slots[a.id]:
                slots = base.slots.copy()
                slots[a.id], slots[b.id] = slots[b.id], slots[a.id]
                yield Schedule(base.gate, slots, base.lower_bound)


def fixed_path(grid: Grid, agent: Agent, table: AgentConstraints,
               assignment: Schedule, deadline: float) -> SearchResult:
    """Kapı zamanı sabit. Hedefe en erken varıştan daha pahalı yolları burada arama."""
    gate = assignment.gate
    slot = assignment.slots[agent.id]
    end = slot + distance(gate, agent.goal)
    failed = set()
    path = []
    expanded = 0

    def visit(p: Cell, t: int) -> bool:
        nonlocal expanded
        if time.perf_counter() >= deadline:
            raise TimeoutError
        if (p, t) in failed or table.is_vertex_blocked(p, t):
            return False
        if t < slot and p == gate:
            return False
        target, due = (gate, slot) if t <= slot else (agent.goal, end)
        if distance(p, target) > due - t:
            return False
        if t == end:
            if table.last_block_time(agent.goal) >= end:
                return False
            path.append(p)
            return True
        expanded += 1
        for q in [p, *grid.neighbors(p)]:
            if not table.is_edge_blocked(p, q, t) and visit(q, t + 1):
                path.append(p)
                return True
        failed.add((p, t))
        return False

    try:
        found = visit(agent.start, 0)
    except TimeoutError:
        return SearchResult(ZAMAN_ASIMI, None, expanded, expanded)
    if not found:
        return SearchResult(YOL_YOK, None, expanded, expanded)
    return SearchResult(BULUNDU, path[::-1], expanded, expanded + 1)
