"""Öncelikli Planlama (Prioritized Planning, PP): temel yöntem.

Ajanlar bir öncelik sırasına göre tek tek planlanır. Her ajan, kendinden önce
planlananların rotalarını rezervasyon tablosunda (``ReservationTable``) görür ve
uzay-zaman A* ile bunlardan kaçınan en erken varış rotasını arar. Bulunan rota
tabloya eklenir; ajan rotası bitince hedefinde kalıcı olarak kalır (G-002 R6).

Sınırlamalar (bilerek; raporda PP'nin özelliği olarak ele alınır):
- **Eksik (incomplete):** Çözüm olsa bile, sıra yüzünden bir ajan için yol
  bulunamayabilir. Örnek: ``scenarios/S-003-cep.json``. Bu durumda sonuç
  COZUM_BULUNAMADI olur ve ``failed_agent`` kaydedilir. Çözümsüzlük kanıtı değildir.
- **Optimal değil:** Her ajan kendi başına optimaldir, toplam maliyet değil.
- Önce planlanan ajan sonrakilere yol vermek için hedefinden ayrılmaz
  (G-002 açık soru 2'deki öneri).

Sonuç durumu ile senaryo etiketi ayrıdır (#14, K-009, G-005, G-007 §6):
PP yalnızca COZULDU, COZUM_BULUNAMADI veya ZAMAN_ASIMI döndürür; asla
COZUMSUZ döndürmez. Senaryonun kanıtlı çözümsüz olup olmadığı
(``known_unsolvable``) PP'nin kararı değildir ve ona bakılmaz; senaryonun bir
etiketi olarak raporda ayrıca verilir.

Seçenekler (``options``):
- ``priority``: ``"id"`` (varsayılan, kimlik sırası), ``"longest_first"``
  (tek başına en kısa yolu en uzun olan önce; eşitlikte kimlik sırası) veya
  açık bir kimlik listesi.
- ``heuristic``: ``"manhattan"`` (varsayılan, proje.docx) veya ``"bfs"``.
"""

from __future__ import annotations

import time
from typing import Any

from mapf.core import status
from mapf.core.constraints import ReservationTable
from mapf.core.scenario import Scenario
from mapf.planners.result import PlannerResult
from mapf.search.astar import BULUNDU, ZAMAN_ASIMI, default_t_max, space_time_astar
from mapf.search.heuristics import HeuristicTable

PRIORITIES = ("id", "longest_first")


def priority_order(scenario: Scenario, priority: Any = "id") -> list[int]:
    ids = [a.id for a in scenario.agents]
    if priority == "id":
        return sorted(ids)
    if priority == "longest_first":
        grid = scenario.grid
        dist = {a.id: grid.bfs_distances(a.start).get(a.goal, 0) for a in scenario.agents}
        return sorted(ids, key=lambda i: (-dist[i], i))
    if isinstance(priority, (list, tuple)):
        if any(type(i) is not int for i in priority) or sorted(priority) != sorted(ids):
            raise ValueError(f"Öncelik listesi bütün ajanları bir kez içermeli: {list(priority)}")
        return list(priority)
    raise ValueError(f"Bilinmeyen öncelik: {priority!r}; seçenekler: {', '.join(PRIORITIES)} veya kimlik listesi")


def plan(scenario: Scenario, time_limit_s: float = 30.0, options: dict[str, Any] | None = None) -> PlannerResult:
    options = options or {}
    started = time.perf_counter()
    deadline = started + time_limit_s

    order = priority_order(scenario, options.get("priority", "id"))
    heuristics = HeuristicTable(scenario.grid, options.get("heuristic", "manhattan"))
    agents = {a.id: a for a in scenario.agents}
    table = ReservationTable()
    plan_: dict[int, list] = {}
    # high_level_nodes: K-009 gereği PP için uygulanamaz (None); 0 "hiç düğüm yok" demek olurdu.
    stats = {"low_level_expanded": 0, "low_level_generated": 0, "low_level_calls": 0, "high_level_nodes": None}
    info: dict[str, Any] = {"priority_order": order, "failed_agent": None}

    def finish(result_status, result_plan, finished_at):
        stats["runtime_s"] = finished_at - started
        return PlannerResult(result_status, result_plan, stats, info)

    finished_at = time.perf_counter()
    for agent_id in order:
        agent = agents[agent_id]
        res = space_time_astar(
            scenario.grid,
            agent.start,
            agent.goal,
            table,
            heuristics.for_goal(agent.goal),
            t_max=default_t_max(scenario.grid, table),
            deadline=deadline,
        )
        stats["low_level_calls"] += 1
        stats["low_level_expanded"] += res.expanded
        stats["low_level_generated"] += res.generated

        finished_at = time.perf_counter()
        if res.status == ZAMAN_ASIMI or finished_at >= deadline:
            info["failed_agent"] = agent_id
            return finish(status.ZAMAN_ASIMI, None, finished_at)
        if res.status != BULUNDU:
            info["failed_agent"] = agent_id
            return finish(status.COZUM_BULUNAMADI, None, finished_at)

        table.add_path(res.path)
        plan_[agent_id] = res.path
        finished_at = time.perf_counter()
        if finished_at >= deadline:
            info["failed_agent"] = agent_id
            return finish(status.ZAMAN_ASIMI, None, finished_at)

    return finish(status.COZULDU, plan_, finished_at)
