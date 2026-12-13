"""SoC öncelikli temel Çatışma Tabanlı Arama (CBS)."""

from __future__ import annotations

import heapq
import itertools
import math
import time
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Callable, Iterator

from mapf.core import status
from mapf.core.constraints import AgentConstraints, EdgeConstraint, VertexConstraint
from mapf.core.grid import Cell
from mapf.core.scenario import Agent, Scenario
from mapf.planners.result import PlannerResult
from mapf.search.astar import BULUNDU, ZAMAN_ASIMI, SearchResult, space_time_astar
from mapf.search.heuristics import HeuristicTable

Constraint = VertexConstraint | EdgeConstraint
Plan = dict[int, list[Cell]]


@dataclass
class _Node:
    paths: Plan
    constraints: dict[int, tuple[Constraint, ...]]
    soc: int


def _at(path: list[Cell], t: int) -> Cell:
    return path[min(t, len(path) - 1)]


Conflict = tuple[Constraint, Constraint]
STRATEGIES = ("first", "first-cache", "cardinal", "cardinal-bypass")


def _conflicts(paths: Plan, deadline: float) -> Iterator[Conflict]:
    """Çatışmaları zaman sırasıyla, iki ayrı dal için yönlü kısıtlar olarak döndürür."""
    if len(paths) < 2:
        return
    ids = sorted(paths)
    horizon = max(len(path) for path in paths.values())
    for t in range(horizon):
        if time.perf_counter() >= deadline:
            return  # Çağıran, tarama bitiminde süreyi tekrar denetler.

        occupied: dict[Cell, int] = {}
        for agent_id in ids:
            cell = _at(paths[agent_id], t)
            if cell in occupied:
                yield VertexConstraint(occupied[cell], cell, t), VertexConstraint(agent_id, cell, t)
            occupied[cell] = agent_id

        if t + 1 == horizon:
            break
        moves: dict[tuple[Cell, Cell], int] = {}
        for agent_id in ids:
            path = paths[agent_id]
            start, end = _at(path, t), _at(path, t + 1)
            if start == end:
                continue
            other = moves.get((end, start))
            if other is not None:
                yield EdgeConstraint(other, end, start, t), EdgeConstraint(agent_id, start, end, t)
            moves[(start, end)] = agent_id
    return


def _first_conflict(paths: Plan, deadline: float) -> Conflict | None:
    return next(_conflicts(paths, deadline), None)


def _select(
    node: _Node, conflicts: list[Conflict],
    probe: Callable[[int, tuple[Constraint, ...]], SearchResult], deadline: float,
) -> tuple[Conflict, list[SearchResult], int] | None:
    """İki dalın kesin en düşük maliyetlerini karşılaştır. Eşitlikte ilk çatışma."""
    best = None
    rank = -1
    for pair in conflicts:
        results = []
        increases = 0
        for c in pair:
            if time.perf_counter() >= deadline:
                return None
            result = probe(c.agent, node.constraints.get(c.agent, ()) + (c,))
            if result.status == ZAMAN_ASIMI:
                return None
            results.append(result)
            if result.path is None or len(result.path) > len(node.paths[c.agent]):
                increases += 1
        if increases > rank:
            rank = increases
            best = pair, results, rank
            if rank == 2:
                break
    return best


def _bypass(paths: Plan, pair: Conflict, probes: list[SearchResult], count: int, deadline: float) -> Plan | None:
    """Geçici kısıtı taşımadan, aynı maliyetle çatışma sayısını kesin azalt."""
    for c, res in zip(pair, probes):
        if res.path is None or len(res.path) != len(paths[c.agent]):
            continue
        candidate = {**paths, c.agent: res.path}
        total = sum(1 for _ in _conflicts(candidate, deadline))
        if time.perf_counter() >= deadline:
            return None
        if total < count:
            return candidate
    return None


def plan(scenario: Scenario, time_limit_s: float = 30.0, options: dict[str, Any] | None = None) -> PlannerResult:
    """Ortak A* ile yalnızca yeni kısıt alan ajanın rotasını değiştirir."""
    started = time.perf_counter()
    if math.isnan(time_limit_s):
        raise ValueError("CBS süre sınırı NaN olamaz")
    deadline = started + time_limit_s
    options = options or {}
    strategy = options.get("strategy", "first")
    if strategy not in STRATEGIES:
        raise ValueError(f"Bilinmeyen CBS stratejisi: {strategy}")
    heuristics = HeuristicTable(scenario.grid, options.get("heuristic", "manhattan"))
    agents = {agent.id: agent for agent in scenario.agents}
    stats = {
        "low_level_calls": 0,
        "low_level_expanded": 0,
        "low_level_generated": 0,
        "high_level_nodes": 0,
        "high_level_generated": 0,
    }

    info = {}
    if strategy != "first":
        info = dict(strategy=strategy, cardinal=0, semi=0, non=0, bypass=0)

    def finish(result_status: str, paths: Plan | None = None) -> PlannerResult:
        finished_at = time.perf_counter()
        stats["runtime_s"] = finished_at - started
        if finished_at >= deadline:
            return PlannerResult(status.ZAMAN_ASIMI, None, stats, info)
        return PlannerResult(result_status, paths, stats, info)

    def search(agent: Agent, constraints: tuple[Constraint, ...]) -> SearchResult:
        result = space_time_astar(
            scenario.grid,
            agent.start,
            agent.goal,
            AgentConstraints(agent.id, constraints),
            heuristics.for_goal(agent.goal),
            deadline=deadline,
        )
        stats["low_level_calls"] += 1
        stats["low_level_expanded"] += result.expanded
        stats["low_level_generated"] += result.generated
        return result

    # Aynı ajan ve kısıtlar farklı kardeşlerde tekrar sorgulanabilir.
    @lru_cache(maxsize=2048)
    def probe(agent_id: int, constraints: tuple[Constraint, ...]) -> SearchResult:
        return search(agents[agent_id], constraints)

    root_paths: Plan = {}
    for agent_id in sorted(agents):
        if time.perf_counter() >= deadline:
            return finish(status.ZAMAN_ASIMI)
        result = search(agents[agent_id], ())
        if result.status == ZAMAN_ASIMI or time.perf_counter() >= deadline:
            return finish(status.ZAMAN_ASIMI)
        if result.status != BULUNDU or result.path is None:
            return finish(status.COZUM_BULUNAMADI)
        root_paths[agent_id] = result.path

    root = _Node(root_paths, {}, sum(len(path) - 1 for path in root_paths.values()))
    order = itertools.count()
    queue = [(root.soc, next(order), root)]
    stats["high_level_generated"] = 1

    while queue and time.perf_counter() < deadline:
        _, _, node = heapq.heappop(queue)
        probes = None
        if strategy in ("first", "first-cache"):
            conflict = _first_conflict(node.paths, deadline)
        else:
            conflicts = list(_conflicts(node.paths, deadline))
            conflict = None
            if conflicts:
                selected = _select(node, conflicts, probe, deadline)
                if selected is None:
                    return finish(status.ZAMAN_ASIMI)
                conflict, probes, rank = selected
                info[("non", "semi", "cardinal")[rank]] += 1
                if strategy == "cardinal-bypass" and rank < 2:
                    candidate = _bypass(node.paths, conflict, probes, len(conflicts), deadline)
                    if candidate is not None:
                        node.paths = candidate
                        info["bypass"] += 1
                        heapq.heappush(queue, (node.soc, next(order), node))
                        continue
        if time.perf_counter() >= deadline:
            return finish(status.ZAMAN_ASIMI)
        if conflict is None:
            return finish(status.COZULDU, node.paths)

        stats["high_level_nodes"] += 1
        for index, constraint in enumerate(conflict):
            agent_id = constraint.agent
            agent_constraints = node.constraints.get(agent_id, ()) + (constraint,)
            if probes is not None:
                result = probes[index]
            elif strategy == "first-cache":
                result = probe(agent_id, agent_constraints)
            else:
                result = search(agents[agent_id], agent_constraints)
            if result.status == ZAMAN_ASIMI or time.perf_counter() >= deadline:
                return finish(status.ZAMAN_ASIMI)
            if result.status != BULUNDU or result.path is None:
                continue

            paths = node.paths.copy()
            paths[agent_id] = result.path
            constraints = node.constraints.copy()
            constraints[agent_id] = agent_constraints
            soc = node.soc + len(result.path) - len(node.paths[agent_id])
            child = _Node(paths, constraints, soc)
            heapq.heappush(queue, (soc, next(order), child))
            stats["high_level_generated"] += 1

    return finish(status.COZUM_BULUNAMADI)
