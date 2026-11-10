"""Senaryo modeli, JSON okuma/yazma ve geçerlilik denetimi.

Sözleşme (G-003 Bölüm 2 ve 5): senaryo bir JSON dosyasıdır, harita satır içidir.
Koordinatlar JSON'da ``[x, y]`` dizisi olarak tutulur.

Geçerlilik (G-002 Bölüm 6):
- V1: Başlangıç ve hedefler harita içinde ve serbest hücrede.
- V2: Başlangıçlar birbirinden, hedefler birbirinden farklı.
- V3: Her hedef, diğer ajanlar yokken kendi başlangıcından erişilebilir.
V1-V3 çözülebilirliği garanti etmez.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from mapf.core.grid import Cell, Grid, GridFormatError


class ScenarioFormatError(ValueError):
    """Senaryo verisi beklenen JSON yapısına uymuyor."""


@dataclass(frozen=True)
class Agent:
    id: int
    start: Cell
    goal: Cell
    name: str | None = None

    @property
    def label(self) -> str:
        """Gösterim için ad; yoksa kimlik."""
        return self.name if self.name is not None else str(self.id)


@dataclass(frozen=True)
class Scenario:
    id: str
    grid: Grid
    agents: tuple[Agent, ...]
    generator: dict[str, Any] | None = None
    known_unsolvable: bool = False
    extra: dict[str, Any] = field(default_factory=dict, compare=False)

    # ---- JSON dönüşümü -------------------------------------------------

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Scenario:
        try:
            grid_data = data["grid"]
            rows = grid_data["rows"]
            if not isinstance(rows, list) or any(not isinstance(row, str) for row in rows):
                raise ScenarioFormatError("grid.rows metin dizisi olmalı")
            grid = Grid(
                width=_int(grid_data["width"], "grid.width"),
                height=_int(grid_data["height"], "grid.height"),
                rows=tuple(rows),
            )
            agents_data = data["agents"]
            if not isinstance(agents_data, list):
                raise ScenarioFormatError("agents dizi olmalı")
            agents = tuple(_agent_from_dict(a, i) for i, a in enumerate(agents_data))
            scenario_id = data["id"]
        except KeyError as exc:
            raise ScenarioFormatError(f"Eksik alan: {exc.args[0]}") from exc
        except GridFormatError as exc:
            raise ScenarioFormatError(f"Harita hatalı: {exc}") from exc
        except TypeError as exc:
            raise ScenarioFormatError(f"Alan türü hatalı: {exc}") from exc
        if not isinstance(scenario_id, str):
            raise ScenarioFormatError("id metin olmalı")
        generator = data.get("generator")
        if generator is not None and not isinstance(generator, dict):
            raise ScenarioFormatError("generator nesne veya null olmalı")
        known_unsolvable = data.get("known_unsolvable", False)
        if not isinstance(known_unsolvable, bool):
            # bool("false") == True olduğu için dönüştürme yapılmaz; yalnızca JSON true/false kabul edilir.
            raise ScenarioFormatError(
                f"known_unsolvable JSON boolean (true veya false) olmalı, bulunan: {known_unsolvable!r}"
            )
        known = {"id", "grid", "agents", "generator", "known_unsolvable"}
        return cls(
            id=scenario_id,
            grid=grid,
            agents=agents,
            generator=generator,
            known_unsolvable=known_unsolvable,
            extra={k: v for k, v in data.items() if k not in known},
        )

    def to_dict(self) -> dict[str, Any]:
        data: dict[str, Any] = {
            "id": self.id,
            "grid": {
                "width": self.grid.width,
                "height": self.grid.height,
                "rows": list(self.grid.rows),
            },
            "agents": [_agent_to_dict(a) for a in self.agents],
            "generator": self.generator,
        }
        if self.known_unsolvable:
            data["known_unsolvable"] = True
        data.update(self.extra)
        return data


def load_scenario(path: str | Path) -> Scenario:
    """JSON senaryo dosyasını okur. Yapı hatalıysa ScenarioFormatError fırlatır.

    Anlamsal geçerlilik (V1-V3) burada denetlenmez; bunun için check_scenario kullanılır.
    """
    with open(path, encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as exc:
            raise ScenarioFormatError(f"{path}: geçersiz JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise ScenarioFormatError(f"{path}: en dış öğe bir JSON nesnesi olmalı")
    return Scenario.from_dict(data)


def save_scenario(scenario: Scenario, path: str | Path) -> None:
    """Senaryoyu okunabilir JSON olarak yazar (UTF-8, Türkçe karakterler korunur)."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(scenario.to_dict(), f, ensure_ascii=False, indent=2)
        f.write("\n")


def check_scenario(scenario: Scenario) -> list[str]:
    """Senaryoyu V1-V3 ve kimlik kuralına göre denetler. Boş liste = geçerli.

    Planlayıcıdan önce çalışır; hata varsa nihai durum GECERSIZ_SENARYO olur (G-003 Bölüm 4).
    """
    errors: list[str] = []
    grid = scenario.grid
    agents = scenario.agents

    if not agents:
        errors.append("Senaryoda ajan yok")
        return errors

    ids = [a.id for a in agents]
    if sorted(ids) != list(range(len(agents))):
        errors.append(f"Ajan kimlikleri 0..{len(agents) - 1} olmalı, bulunan: {ids}")

    # V1
    for a in agents:
        for role, cell in (("başlangıç", a.start), ("hedef", a.goal)):
            if not grid.in_bounds(cell):
                errors.append(f"V1: ajan {a.label} {role} {cell} harita dışında")
            elif not grid.is_free(cell):
                errors.append(f"V1: ajan {a.label} {role} {cell} engel hücresinde")

    # V2
    for role, attr in (("başlangıç", "start"), ("hedef", "goal")):
        seen: dict[Cell, Agent] = {}
        for a in agents:
            cell = getattr(a, attr)
            if cell in seen:
                errors.append(f"V2: ajan {seen[cell].label} ve {a.label} aynı {role} hücresinde {cell}")
            else:
                seen[cell] = a

    # V3 (V1'i geçen ajanlar için)
    for a in agents:
        if grid.is_free(a.start) and grid.is_free(a.goal):
            if a.goal not in grid.bfs_distances(a.start):
                errors.append(f"V3: ajan {a.label} hedefi {a.goal}, başlangıcı {a.start}'dan erişilemez")

    return errors


# ---- yardımcılar ----------------------------------------------------------


def _int(value: Any, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ScenarioFormatError(f"{name} tam sayı olmalı, bulunan: {value!r}")
    return value


def _cell(value: Any, name: str) -> Cell:
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ScenarioFormatError(f"{name} [x, y] biçiminde olmalı, bulunan: {value!r}")
    return (_int(value[0], f"{name}[0]"), _int(value[1], f"{name}[1]"))


def _agent_from_dict(data: Any, index: int) -> Agent:
    if not isinstance(data, dict):
        raise ScenarioFormatError(f"agents[{index}] bir nesne olmalı")
    try:
        name = data.get("name")
        if name is not None and not isinstance(name, str):
            raise ScenarioFormatError(f"agents[{index}].name metin olmalı")
        return Agent(
            id=_int(data["id"], f"agents[{index}].id"),
            start=_cell(data["start"], f"agents[{index}].start"),
            goal=_cell(data["goal"], f"agents[{index}].goal"),
            name=name,
        )
    except KeyError as exc:
        raise ScenarioFormatError(f"agents[{index}] içinde eksik alan: {exc.args[0]}") from exc


def _agent_to_dict(agent: Agent) -> dict[str, Any]:
    data: dict[str, Any] = {"id": agent.id}
    if agent.name is not None:
        data["name"] = agent.name
    data["start"] = list(agent.start)
    data["goal"] = list(agent.goal)
    return data
