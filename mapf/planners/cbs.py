"""SoC öncelikli temel Çatışma Tabanlı Arama (CBS)."""

from __future__ import annotations

import heapq
import itertools
import math
import time
from dataclasses import dataclass
from typing import Any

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


def _first_conflict(paths: Plan, deadline: float) -> tuple[Constraint, Constraint] | None:
    """İlk çatışmayı, iki ayrı dal için yönlü kısıtlar olarak döndürür."""
    if len(paths) < 2:
        return None
    ids = sorted(paths)
    horizon = max(len(path) for path in paths.values())
    for t in range(horizon):
        if time.perf_counter() >= deadline:
            return None  # Çağıran, tarama bitiminde süreyi tekrar denetler.

        occupied: dict[Cell, int] = {}
        for agent_id in ids:
            cell = _at(paths[agent_id], t)
            if cell in occupied:
                return VertexConstraint(occupied[cell], cell, t), VertexConstraint(agent_id, cell, t)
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
                return EdgeConstraint(other, end, start, t), EdgeConstraint(agent_id, start, end, t)
            moves[(start, end)] = agent_id
    return None


def plan(scenario: Scenario, time_limit_s: float = 30.0, options: dict[str, Any] | None = None) -> PlannerResult:
    """Ortak A* ile yalnızca yeni kısıt alan ajanın rotasını değiştirir."""
    started = time.perf_counter()
    if math.isnan(time_limit_s):
        raise ValueError("CBS süre sınırı NaN olamaz")
    deadline = started + time_limit_s
    options = options or {}
    heuristics = HeuristicTable(scenario.grid, options.get("heuristic", "manhattan"))
    agents = {agent.id: agent for agent in scenario.agents}
    stats = {
        "low_level_calls": 0,
        "low_level_expanded": 0,
        "low_level_generated": 0,
        "high_level_nodes": 0,
        "high_level_generated": 0,
    }

    def finish(result_status: str, paths: Plan | None = None) -> PlannerResult:
        finished_at = time.perf_counter()
        stats["runtime_s"] = finished_at - started
        if finished_at >= deadline:
            return PlannerResult(status.ZAMAN_ASIMI, None, stats)
        return PlannerResult(result_status, paths, stats)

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
        conflict = _first_conflict(node.paths, deadline)
        if time.perf_counter() >= deadline:
            return finish(status.ZAMAN_ASIMI)
        if conflict is None:
            return finish(status.COZULDU, node.paths)

        stats["high_level_nodes"] += 1
        for constraint in conflict:
            agent_id = constraint.agent
            agent_constraints = node.constraints.get(agent_id, ()) + (constraint,)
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
