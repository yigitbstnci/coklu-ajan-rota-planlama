"""G-030/G-031. Tek ve paralel geçit gevşetmesi ve sabit maliyetli yol araması."""
from __future__ import annotations

import time
from dataclasses import dataclass, replace
from functools import lru_cache

from mapf.core.constraints import AgentConstraints
from mapf.core.grid import Cell, Grid
from mapf.core.scenario import Agent, Scenario
from mapf.search.astar import BULUNDU, YOL_YOK, ZAMAN_ASIMI, SearchResult


@dataclass(frozen=True)
class Schedule:
    gate: Cell  # İlk geçidin sol ucu
    slots: dict[int, int]
    lower_bound: int
    entrances: dict[int, Cell]
    length: int


def distance(a: Cell, b: Cell) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def schedule(scenario: Scenario, deadline: float) -> Schedule | None:
    """Açık odalar arasındaki paralel, tek sıra geçitleri ızgaradan tanı."""
    grid = scenario.grid
    if not (1 <= len(scenario.agents) <= 32 and 2 <= grid.height <= 64 and 3 <= grid.width <= 64):
        return None
    walls = [(x, y) for y, row in enumerate(grid.rows) for x, c in enumerate(row) if c == "#"]
    if not walls:
        return None
    x, right = min(i for i, _ in walls), max(i for i, _ in walls)
    if x == 0 or right == grid.width - 1:
        return None
    length = right - x + 1
    channels = []
    for y, row in enumerate(grid.rows):
        band = row[x:right+1]
        if band == "." * length:
            if channels and y == channels[-1] + 1:
                return None
            channels.append(y)
        elif band != "#" * length:
            return None
    if not channels:
        return None
    for a in scenario.agents:
        lo, hi = sorted((a.start[0], a.goal[0]))
        if not (lo < x and hi > right):
            return None

    def entrance(a, y):
        return (x if a.start[0] < x else right, y)

    agents = scenario.agents

    @lru_cache(maxsize=4096)
    def channel(y, ids):
        queues = ([], [])
        tail = 0
        for i in ids:
            a = by_id[i]
            start = entrance(a, y)
            queues[int(a.start[0] > right)].append((distance(a.start, start), i))
            tail += distance(start, a.goal)
        return _queue_cost(queues, tail, length, deadline)

    by_id = {a.id: a for a in agents}
    if len(channels) == 1:
        y = channels[0]
        cost, entries = channel(y, tuple(by_id))
        return Schedule((x, y), {i: t for t, i in entries}, cost,
                        {a.id: entrance(a, y) for a in agents}, length)

    # Çoklu geçitlerde atamaları dal-sınırla tara. Bitmeyen tarama sertifika vermez.
    if len(channels) > 4:
        return None
    choices = {}
    for a in agents:
        choices[a.id] = sorted((distance(a.start, entrance(a, y)) + distance(entrance(a, y), a.goal), y)
                               for y in channels)
    ids = sorted(by_id, key=lambda i: choices[i][0][0] - choices[i][1][0])
    remaining = sum(choices[i][0][0] for i in ids)
    best = None
    groups = {y: () for y in channels}
    visited = 0

    def assign(k, bound):
        nonlocal best, visited
        visited += 1
        if visited > 10000 or time.perf_counter() >= deadline:
            raise TimeoutError
        if best is not None and bound >= best.lower_bound:
            return
        if k == len(ids):
            slots, gates = {}, {}
            for y, group in groups.items():
                _, entries = channel(y, group)
                for t, i in entries:
                    slots[i] = t
                    gates[i] = entrance(by_id[i], y)
            best = Schedule((x, channels[0]), slots, bound, gates, length)
            return
        i = ids[k]
        for cost, y in choices[i]:
            minimum = choices[i][0][0]
            if best is not None and bound - minimum + cost >= best.lower_bound:
                break
            old = groups[y]
            groups[y] = old + (i,)
            change = channel(y, groups[y])[0] - channel(y, old)[0]
            assign(k + 1, bound - minimum + change)
            groups[y] = old

    assign(0, remaining)
    return best


def _queue_cost(queues, tail, length, deadline):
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
            gap = 0 if last == -1 else (1 if last == direction else length + 2)
            slot = max(release, t + gap)
            cost, rest = best(i + (direction == 0), j + (direction == 1), direction, slot)
            choices.append((slot + cost, ((slot, agent),) + rest))
        return min(choices) if choices else (0, ())

    try:
        cost, entries = best(0, 0, -1, 0)
        return cost + tail, entries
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
            if base.entrances[a.id] != base.entrances[b.id]:
                continue
            if distance(b.start, base.entrances[b.id]) <= base.slots[a.id]:
                slots = base.slots.copy()
                slots[a.id], slots[b.id] = slots[b.id], slots[a.id]
                yield replace(base, slots=slots)


def fixed_path(grid: Grid, agent: Agent, table: AgentConstraints,
               assignment: Schedule, deadline: float) -> SearchResult:
    """Kapı zamanı sabit. Hedefe en erken varıştan daha pahalı yolları burada arama."""
    gate = assignment.entrances[agent.id]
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
