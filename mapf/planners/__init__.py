"""Üst seviye koordinatörler. Her biri ``plan(scenario, time_limit_s, options) -> PlannerResult`` sağlar.

``tek``: tek ajan için doğrudan uzay-zaman A* (7. hafta ilk çalışan bütün).
Öncelikli planlama (PP) ve CBS ayrı modüllerde eklenir ve bu kayda yazılır;
ortak sonuç tipi ``result.py`` hiçbir koordinatöre bağlı değildir.
"""

from mapf.planners import single_agent
from mapf.planners.result import PlannerResult

PLANNERS = {
    "tek": single_agent.plan,
}

__all__ = ["PLANNERS", "PlannerResult"]
