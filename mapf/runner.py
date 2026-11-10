"""Tek bir senaryo koşusu: geçerlilik denetimi -> planlayıcı -> bağımsız doğrulama.

Nihai durum G-003 Bölüm 4'teki akışa göre burada verilir:

    check_scenario --hata--> GECERSIZ_SENARYO
    planner.plan  --istisna--> HATA
    plan var      --> validate --> COZULDU | GECERSIZ_CIKTI
    plan yok      --> COZUM_BULUNAMADI | ZAMAN_ASIMI (planlayıcının durumu aynen)

Kanıtlı çözümsüzlük koşunun değil senaryonun bilgisidir (K-009): durum
değiştirilmez, ``known_unsolvable`` sonuçta ayrı bir alan olarak raporlanır.

Deney altyapısı da bu fonksiyonu kullanacak; iki yöntem aynı akıştan geçer.
Bu teslimde kayıtlı tek koordinatör ``tek`` (tek ajan A*); PP ve CBS eklendiğinde
``PLANNERS`` kaydı üzerinden aynı akışa girer.
"""

from __future__ import annotations

import time
import traceback
from dataclasses import dataclass, replace
from typing import Any

from mapf.core import status
from mapf.core.scenario import Scenario, check_scenario
from mapf.planners import PLANNERS, PlannerResult
from mapf.validate import ValidationReport, validate


@dataclass
class RunResult:
    scenario_id: str
    planner: str
    status: str
    planner_result: PlannerResult | None = None
    report: ValidationReport | None = None
    scenario_errors: list[str] | None = None
    error: str | None = None
    wall_time_s: float = 0.0
    known_unsolvable: bool = False  # senaryo etiketi; koşu durumunu etkilemez (K-009)

    @property
    def soc(self) -> int | None:
        return self.report.soc if self.status == status.COZULDU else None

    @property
    def makespan(self) -> int | None:
        return self.report.makespan if self.status == status.COZULDU else None

    def to_dict(self) -> dict[str, Any]:
        pr = self.planner_result
        return {
            "scenario": self.scenario_id,
            "planner": self.planner,
            "status": self.status,
            "known_unsolvable": self.known_unsolvable,
            "soc": self.soc,
            "makespan": self.makespan,
            "planner_status": pr.status if pr else None,
            "stats": pr.stats if pr else {},
            "info": pr.info if pr else {},
            "plan": {str(k): [list(c) for c in v] for k, v in pr.plan.items()} if pr and pr.plan else None,
            "validation": self.report.to_dict() if self.report else None,
            "scenario_errors": self.scenario_errors,
            "error": self.error,
            "wall_time_s": self.wall_time_s,
        }


def select_agents(scenario: Scenario, ids: list[int]) -> Scenario:
    """Senaryodan yalnızca verilen ajanları alır ve 0'dan yeniden numaralandırır (tek ajanlı koşular için).

    Alt senaryo ``known_unsolvable`` etiketini devralmaz: ajanların bir kısmı
    kanıtlı çözümsüz bir senaryodan alınsa da kendi başına çözülebilir olabilir.
    """
    by_id = {a.id: a for a in scenario.agents}
    missing = [i for i in ids if i not in by_id]
    if missing:
        raise ValueError(f"Senaryoda olmayan ajan kimlikleri: {missing}")
    agents = tuple(replace(by_id[old], id=new) for new, old in enumerate(ids))
    suffix = "+".join(by_id[i].label for i in ids)
    return replace(scenario, id=f"{scenario.id}[{suffix}]", agents=agents, known_unsolvable=False)


def run_scenario(
    scenario: Scenario,
    planner: str = "tek",
    time_limit_s: float = 30.0,
    options: dict[str, Any] | None = None,
) -> RunResult:
    started = time.perf_counter()
    result = RunResult(
        scenario_id=scenario.id, planner=planner, status=status.HATA, known_unsolvable=scenario.known_unsolvable
    )

    errors = check_scenario(scenario)
    if errors:
        result.status = status.GECERSIZ_SENARYO
        result.scenario_errors = errors
    else:
        try:
            plan_fn = PLANNERS[planner]
            result.planner_result = plan_fn(scenario, time_limit_s, options or {})
        except Exception as exc:  # noqa: BLE001 - her istisna HATA olarak raporlanır
            result.status = status.HATA
            result.error = "".join(traceback.format_exception_only(type(exc), exc)).strip()
        else:
            pr = result.planner_result
            if pr.plan is not None:
                result.report = validate(scenario, pr.plan)
                result.status = status.COZULDU if result.report.valid else status.GECERSIZ_CIKTI
            else:
                result.status = pr.status  # ZAMAN_ASIMI / COZUM_BULUNAMADI korunur

    result.wall_time_s = time.perf_counter() - started
    return result
