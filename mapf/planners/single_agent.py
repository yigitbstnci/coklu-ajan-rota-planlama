"""Tek ajan uyarlayıcısı: ortak uzay-zaman A*'ı koordinatör sözleşmesiyle çağırır.

7. haftanın ilk çalışan bütünü içindir (G-013 alt görevi): senaryo okuma -> A*
-> bağımsız doğrulama -> sonuç gösterimi akışı, öncelikli planlamadan (PP)
bağımsız olarak çalışır. Kısıt tablosu boştur; başka ajan olmadığı için
rezervasyon gerekmez.

Yalnızca tek ajanlı senaryo kabul edilir. Birden çok ajan varsa ``ValueError``
yükseltilir; çok ajanlı koşu PP ve CBS koordinatörlerinin işidir.

A* sonucu koordinatör durumuna şöyle çevrilir:

    BULUNDU     -> COZULDU (iddia; nihai durumu doğrulayıcı belirler)
    YOL_YOK     -> COZUM_BULUNAMADI (çözümsüzlük kanıtı değildir)
    ZAMAN_ASIMI -> ZAMAN_ASIMI

Senaryonun ``known_unsolvable`` etiketine bakılmaz (K-009).

Seçenekler (``options``):
- ``heuristic``: ``"manhattan"`` (varsayılan, proje.docx) veya ``"bfs"``.
"""

from __future__ import annotations

import time
from typing import Any

from mapf.core import status
from mapf.core.constraints import EMPTY
from mapf.core.scenario import Scenario
from mapf.planners.result import PlannerResult
from mapf.search.astar import BULUNDU, ZAMAN_ASIMI, space_time_astar
from mapf.search.heuristics import HeuristicTable

_STATUS = {BULUNDU: status.COZULDU, ZAMAN_ASIMI: status.ZAMAN_ASIMI}


def single_agent_error(scenario: Scenario) -> str | None:
    """Senaryo tek ajanlı değilse açıklayıcı hata metni, değilse ``None``."""
    n = len(scenario.agents)
    if n == 1:
        return None
    return (
        f"Tek ajan yolu yalnızca bir ajanı planlar; senaryoda {n} ajan var. "
        "Bir ajan seçin (örn. --agents 0). Çok ajanlı koşu öncelikli planlama (PP) ile yapılır."
    )


def plan(scenario: Scenario, time_limit_s: float = 30.0, options: dict[str, Any] | None = None) -> PlannerResult:
    error = single_agent_error(scenario)
    if error:
        raise ValueError(error)

    options = options or {}
    started = time.perf_counter()
    heuristics = HeuristicTable(scenario.grid, options.get("heuristic", "manhattan"))
    agent = scenario.agents[0]

    res = space_time_astar(
        scenario.grid,
        agent.start,
        agent.goal,
        EMPTY,
        heuristics.for_goal(agent.goal),
        deadline=started + time_limit_s,
    )

    result_status = _STATUS.get(res.status, status.COZUM_BULUNAMADI)
    stats = {
        "runtime_s": time.perf_counter() - started,
        "low_level_expanded": res.expanded,
        "low_level_generated": res.generated,
        "low_level_calls": 1,
        # K-009: üst seviye düğüm yalnızca CBS'de anlamlıdır; burada uygulanamaz.
        "high_level_nodes": None,
    }
    info = {"failed_agent": None if result_status == status.COZULDU else agent.id}
    plan_ = {agent.id: res.path} if result_status == status.COZULDU else None
    return PlannerResult(result_status, plan_, stats, info)
