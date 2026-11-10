"""Bağımsız plan doğrulayıcı (G-003 Bölüm 3, G-002 Bölüm 2-4).

Bu modül yalnızca ``mapf.core``'u içe aktarır; planlayıcı kodunu (A*, PP, CBS)
asla kullanmaz. Böylece bir planlayıcı hatası doğrulayıcıya bulaşamaz.

Kurallar:
- Rota ``path[t]`` = ``t`` anındaki hücre; ``path[0]`` başlangıç, ``path[-1]`` hedef.
- Ardışık iki hücre aynı (bekleme) ya da 4-komşu olmalı.
- Rota bittikten sonra ajan sonsuza kadar ``path[-1]``'de kabul edilir (R6).
- Düğüm çatışması: iki ajan aynı ``t``'de aynı hücrede.
- Kenar çatışması: ``t -> t+1`` adımında iki ajan yer değiştirir.
- Takip serbesttir (R5): aynı adımda boşalan hücreye girmek çatışma değildir.
- Maliyet ``C_i`` = hedefe son kez varıp bir daha ayrılmadığı ``t`` (R9).
  ``soc`` ve ``makespan`` yalnızca plan geçerliyse doldurulur (R12).
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping, Sequence

from mapf.core.grid import Cell
from mapf.core.scenario import Scenario

Path_ = list[Cell]
Plan = Mapping[int, Sequence[Cell]]

# İhlal türleri (G-003 Bölüm 3).
EKSIK_AJAN = "EKSIK_AJAN"
BILINMEYEN_AJAN = "BILINMEYEN_AJAN"
GECERSIZ_PLAN_BICIMI = "GECERSIZ_PLAN_BICIMI"
YANLIS_BASLANGIC = "YANLIS_BASLANGIC"
YANLIS_HEDEF = "YANLIS_HEDEF"
SINIR_DISI = "SINIR_DISI"
ENGEL = "ENGEL"
GECERSIZ_HAREKET = "GECERSIZ_HAREKET"
DUGUM_CATISMASI = "DUGUM_CATISMASI"
KENAR_CATISMASI = "KENAR_CATISMASI"


@dataclass(frozen=True)
class Violation:
    """Tek bir kural ihlali.

    Tek ajanlı ihlallerde ``agent`` doludur. Çatışmalarda ``a1 < a2``; kenar
    çatışmasında ``from_cell -> to_cell`` yönü ``a1``'in hareketidir.
    """

    kind: str
    t: int | None = None
    agent: int | None = None
    a1: int | None = None
    a2: int | None = None
    cell: Cell | None = None
    from_cell: Cell | None = None
    to_cell: Cell | None = None

    def to_dict(self) -> dict[str, Any]:
        """G-003 Bölüm 5'teki JSON biçimi; boş alanlar yazılmaz."""
        data: dict[str, Any] = {"kind": self.kind}
        if self.agent is not None:
            data["agent"] = self.agent
        if self.a1 is not None:
            data["a1"] = self.a1
            data["a2"] = self.a2
        if self.cell is not None:
            data["cell"] = list(self.cell)
        if self.from_cell is not None:
            data["from"] = list(self.from_cell)
            data["to"] = list(self.to_cell)
        if self.t is not None:
            data["t"] = self.t
        return data


@dataclass(frozen=True)
class ValidationReport:
    valid: bool
    violations: tuple[Violation, ...]
    soc: int | None = None
    makespan: int | None = None
    costs: dict[int, int] = field(default_factory=dict, compare=False)

    def to_dict(self) -> dict[str, Any]:
        return {
            "valid": self.valid,
            "violations": [v.to_dict() for v in self.violations],
            "soc": self.soc,
            "makespan": self.makespan,
        }


def validate(scenario: Scenario, plan: Plan) -> ValidationReport:
    """Planı senaryoya göre doğrular; ihlalleri ve geçerliyse maliyeti döndürür."""
    if not isinstance(plan, Mapping) or any(not _is_int(key) for key in plan):
        return ValidationReport(False, (Violation(GECERSIZ_PLAN_BICIMI),))

    format_violations: list[Violation] = []
    for agent_id, path in plan.items():
        if not isinstance(path, Sequence) or isinstance(path, (str, bytes, bytearray)):
            format_violations.append(Violation(GECERSIZ_PLAN_BICIMI, agent=agent_id))
            continue
        for t, cell in enumerate(path):
            if not _is_cell(cell):
                format_violations.append(Violation(GECERSIZ_PLAN_BICIMI, agent=agent_id, t=t))
    if format_violations:
        return ValidationReport(False, tuple(format_violations))

    violations: list[Violation] = []
    grid = scenario.grid
    agents = {a.id: a for a in scenario.agents}

    for agent_id in sorted(set(plan) - set(agents)):
        violations.append(Violation(BILINMEYEN_AJAN, agent=agent_id))

    paths: dict[int, Path_] = {}
    for agent_id, agent in agents.items():
        raw = plan.get(agent_id)
        if not raw:
            violations.append(Violation(EKSIK_AJAN, agent=agent_id))
            continue
        path = [tuple(c) for c in raw]
        paths[agent_id] = path

        if path[0] != agent.start:
            violations.append(Violation(YANLIS_BASLANGIC, agent=agent_id, t=0, cell=path[0]))
        if path[-1] != agent.goal:
            violations.append(Violation(YANLIS_HEDEF, agent=agent_id, t=len(path) - 1, cell=path[-1]))
        for t, cell in enumerate(path):
            if not grid.in_bounds(cell):
                violations.append(Violation(SINIR_DISI, agent=agent_id, t=t, cell=cell))
            elif not grid.is_free(cell):
                violations.append(Violation(ENGEL, agent=agent_id, t=t, cell=cell))
        for t in range(len(path) - 1):
            (x0, y0), (x1, y1) = path[t], path[t + 1]
            if abs(x1 - x0) + abs(y1 - y0) > 1:
                violations.append(
                    Violation(GECERSIZ_HAREKET, agent=agent_id, t=t, from_cell=path[t], to_cell=path[t + 1])
                )

    violations.extend(_find_conflicts(paths))

    if violations:
        return ValidationReport(valid=False, violations=tuple(violations))

    costs = {i: _cost(paths[i], agents[i].goal) for i in sorted(paths)}
    return ValidationReport(
        valid=True,
        violations=(),
        soc=sum(costs.values()),
        makespan=max(costs.values()),
        costs=costs,
    )


def plan_from_dict(data: Mapping[str, Any]) -> dict[int, Path_]:
    """JSON'dan gelen planı (``{"0": [[x, y], ...]}``) Python tiplerine çevirir."""
    if not isinstance(data, Mapping):
        raise ValueError("Plan bir JSON nesnesi olmalı")

    plan: dict[int, Path_] = {}
    for key, cells in data.items():
        if not isinstance(key, str):
            raise ValueError(f"Ajan anahtarı geçersiz: {key!r}")
        try:
            agent_id = int(key)
        except ValueError as exc:
            raise ValueError(f"Ajan anahtarı geçersiz: {key!r}") from exc
        if str(agent_id) != key:
            raise ValueError(f"Ajan anahtarı geçersiz: {key!r}")
        if not isinstance(cells, list):
            raise ValueError(f"Ajan {key} rotası bir JSON dizisi olmalı")
        path: Path_ = []
        for t, cell in enumerate(cells):
            if not isinstance(cell, list) or not _is_cell(cell):
                raise ValueError(f"Ajan {key}, t={t}: hücre iki tam sayı içeren JSON dizisi olmalı")
            path.append((cell[0], cell[1]))
        plan[agent_id] = path
    return plan


def plan_to_dict(plan: Plan) -> dict[str, list[list[int]]]:
    return {str(i): [list(c) for c in plan[i]] for i in sorted(plan)}


def load_plan(path: str | Path) -> dict[int, Path_]:
    with open(path, encoding="utf-8") as f:
        return plan_from_dict(json.load(f, object_pairs_hook=_unique_json_object))


# ---- yardımcılar ----------------------------------------------------------


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_cell(value: Any) -> bool:
    return isinstance(value, (list, tuple)) and len(value) == 2 and all(_is_int(n) for n in value)


def _unique_json_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    data: dict[str, Any] = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f"Plan JSON'unda tekrarlanan anahtar: {key!r}")
        data[key] = value
    return data


def _at(path: Path_, t: int) -> Cell:
    """Rota bittikten sonra ajan hedefinde bekler (R6)."""
    return path[t] if t < len(path) else path[-1]


def _find_conflicts(paths: dict[int, Path_]) -> list[Violation]:
    if len(paths) < 2:
        return []
    horizon = max(len(p) for p in paths.values())
    ids = sorted(paths)
    found: list[Violation] = []

    for t in range(horizon):
        # Düğüm çatışmaları: aynı hücredeki her ajan, o hücreye ilk yerleşenle eşleştirilir.
        occupant: dict[Cell, int] = {}
        for i in ids:
            cell = _at(paths[i], t)
            if cell in occupant:
                found.append(Violation(DUGUM_CATISMASI, a1=occupant[cell], a2=i, cell=cell, t=t))
            else:
                occupant[cell] = i

        if t + 1 >= horizon:
            continue
        # Kenar çatışmaları: (u -> v) hareketi ile (v -> u) hareketi aynı adımda.
        moves: dict[tuple[Cell, Cell], int] = {}
        for i in ids:
            u, v = _at(paths[i], t), _at(paths[i], t + 1)
            if u == v:
                continue
            other = moves.get((v, u))
            if other is not None:
                found.append(Violation(KENAR_CATISMASI, a1=other, a2=i, from_cell=v, to_cell=u, t=t))
            moves[(u, v)] = i
    return found


def _cost(path: Path_, goal: Cell) -> int:
    """Hedefe son kez varılan zaman; başlangıçta zaten hedefteyse 0 (R9)."""
    cost = 0
    for t, cell in enumerate(path):
        if cell != goal:
            cost = t + 1
    return cost
