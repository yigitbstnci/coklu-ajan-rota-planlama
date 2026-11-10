"""Üst seviye koordinatörler. Her biri ``plan(scenario, time_limit_s, options) -> PlannerResult`` sağlar."""

from mapf.planners import prioritized
from mapf.planners.result import PlannerResult

PLANNERS = {
    "pp": prioritized.plan,
}

__all__ = ["PLANNERS", "PlannerResult"]
