"""Üst seviye koordinatörler. Her biri ``plan(scenario, time_limit_s, options) -> PlannerResult`` sağlar.

``tek``: tek ajan için doğrudan uzay-zaman A* (7. hafta ilk çalışan bütün).
``pp``: öncelikli planlama. PP modülü yalnızca bu koordinatör çağrılınca yüklenir.
"""

from typing import Any

from mapf.core.scenario import Scenario
from mapf.planners import single_agent
from mapf.planners.result import PlannerResult


def _plan_pp(
    scenario: Scenario, time_limit_s: float = 30.0, options: dict[str, Any] | None = None
) -> PlannerResult:
    from mapf.planners.prioritized import plan

    return plan(scenario, time_limit_s, options)


PLANNERS = {
    "tek": single_agent.plan,
    "pp": _plan_pp,
}

__all__ = ["PLANNERS", "PlannerResult"]
