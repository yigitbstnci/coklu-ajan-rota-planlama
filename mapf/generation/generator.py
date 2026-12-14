"""G-018: Tekrar üretilebilir deney haritaları ve senaryo kümesi.

G-005 protokolündeki üç 32×32 düzeni üretir:

- ``random``: Tüm hücreler arasından tam ``floor(oran × hücre + 0.5)`` engel
  (``%20`` için 205 / 1024) düzgün dağılımla seçilir. Serbest hücreler tek bağlı
  bileşen değilse aynı rastgele akışla yeniden denenir; ``max_attempts`` aşılırsa
  ``GenerationError`` fırlatılır. Tohum değiştirilmez.
- ``warehouse``: 2 sütun × 6 satır raflar, raflar arasında ve çevrede 1 hücre
  koridor. Sığan raf sayısından artan kenar payı iki kenara bölünür
  (küçük yarı sol/üst, büyük yarı sağ/alt).
- ``bottleneck``: Ortadaki dikey duvar (``x = width // 2``) iki odayı tek hücrelik
  kapıyla (``y = height // 2``) bağlar. Bekleme cebi yoktur (0). Çift kimlikli
  ajanlar sol odadan sağ odaya, tek kimlikliler sağdan sola gider.

Ajan yerleşimi: başlangıçlar ve hedefler, ilgili serbest hücrelerden tekrarsız
örneklenir; hiçbir başlangıç hücresi herhangi bir hedefle çakışmaz. Bu kurallar
V1–V3'ü sağlar, çok ajanlı çözülebilirliği garanti etmez.

Rastgelelik yalnızca ``random.Random(seed)`` yerel üretecinden gelir; global
``random`` durumu kullanılmaz. Harita ajan yerleşiminden önce üretildiği için aynı
tohumdaki rastgele harita ajan sayısından bağımsızdır.
"""

from __future__ import annotations

import hashlib
import json
import random
from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any

from mapf.core.grid import FREE, OBSTACLE, Cell, Grid
from mapf.core.scenario import Agent, Scenario, check_scenario

GENERATOR_NAME = "mapf.generation"
GENERATOR_VERSION = "1.0.0"

MAP_TYPES: tuple[str, ...] = ("random", "warehouse", "bottleneck")
AGENT_COUNTS: tuple[int, ...] = (2, 4, 8)
SEEDS: tuple[int, ...] = (11, 22, 33)

WIDTH = 32
HEIGHT = 32
OBSTACLE_RATIO = 0.2
SHELF_WIDTH = 2
SHELF_HEIGHT = 6
CORRIDOR_WIDTH = 1
DEFAULT_MAX_ATTEMPTS = 100

MANIFEST_SCHEMA_VERSION = 1
DEFAULT_OUTPUT_DIR = "scenarios/generated"
MANIFEST_NAME = "manifest.json"


class GenerationParameterError(ValueError):
    """Üretici parametreleri geçersiz."""


class GenerationError(RuntimeError):
    """Geçerli parametrelerle sınırlı deneme içinde senaryo üretilemedi."""


@dataclass(frozen=True)
class _Map:
    grid: Grid
    parameters: dict[str, Any]
    attempts: int


# ---- kimlik ve parametre denetimi ------------------------------------------


def scenario_id(map_type: str, agent_count: int, seed: int) -> str:
    """Örn. ``random-a02-s11``. Pilot dosyalarındaki ``S-...`` kimliklerinden ayrıdır."""
    return f"{map_type}-a{agent_count:02d}-s{seed}"


def _require_int(value: Any, name: str, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise GenerationParameterError(f"{name} tam sayı olmalı, bulunan: {value!r}")
    if value < minimum:
        raise GenerationParameterError(f"{name} en az {minimum} olmalı, bulunan: {value}")
    return value


def obstacle_count(cell_count: int, ratio: float) -> int:
    """Hedef orana en yakın tam engel sayısı; yarım değer yukarı yuvarlanır.

    Ondalık oran ``repr`` üzerinden tam kesre çevrilir, böylece kayan nokta hatası
    yuvarlamayı etkilemez. ``0.2 × 1024 = 204.8 → 205``.
    """
    exact = Fraction(repr(ratio)) * cell_count
    return int(exact + Fraction(1, 2))  # pozitif değerde floor(x + 0.5)


# ---- harita düzenleri -------------------------------------------------------


def _rows_from_obstacles(width: int, height: int, obstacles: set[Cell]) -> tuple[str, ...]:
    return tuple(
        "".join(OBSTACLE if (x, y) in obstacles else FREE for x in range(width)) for y in range(height)
    )


def free_space_connected(grid: Grid) -> bool:
    """Tüm serbest hücreler 4-komşulukla tek bileşen mi?"""
    free = list(grid.free_cells())
    if not free:
        return False
    seen = {free[0]}
    queue = deque([free[0]])
    while queue:
        for nxt in grid.neighbors(queue.popleft()):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return len(seen) == len(free)


def _random_map(rng: random.Random, width: int, height: int, ratio: float, max_attempts: int) -> _Map:
    if isinstance(ratio, bool) or not isinstance(ratio, (int, float)) or not 0 <= ratio < 1:
        raise GenerationParameterError(f"obstacle_ratio 0 ≤ oran < 1 olmalı, bulunan: {ratio!r}")
    cells = [(x, y) for y in range(height) for x in range(width)]
    count = obstacle_count(len(cells), ratio)
    if count >= len(cells):
        raise GenerationParameterError("Engel sayısı tüm hücreleri kaplıyor")
    for attempt in range(1, max_attempts + 1):
        obstacles = set(rng.sample(cells, count))
        grid = Grid(width=width, height=height, rows=_rows_from_obstacles(width, height, obstacles))
        if free_space_connected(grid):
            params = {
                "width": width,
                "height": height,
                "obstacle_ratio": ratio,
                "obstacle_count": count,
                "obstacle_count_rule": "floor(obstacle_ratio * width * height + 0.5)",
                "connectivity": "tüm serbest hücreler tek 4-komşu bileşen; değilse aynı akışla yeniden dene",
                "max_attempts": max_attempts,
            }
            return _Map(grid, params, attempt)
    raise GenerationError(
        f"random harita {max_attempts} denemede bağlı serbest alan üretmedi "
        f"({width}×{height}, {count} engel); tohum değiştirilmedi"
    )


def warehouse_layout(width: int, height: int) -> dict[str, int]:
    """Raf sayısı ve kenar payları. Artan pay iki kenara bölünür."""
    step_x = SHELF_WIDTH + CORRIDOR_WIDTH
    step_y = SHELF_HEIGHT + CORRIDOR_WIDTH
    cols = (width - CORRIDOR_WIDTH) // step_x
    rows = (height - CORRIDOR_WIDTH) // step_y
    if cols < 1 or rows < 1:
        raise GenerationParameterError(
            f"warehouse için harita en az {CORRIDOR_WIDTH + step_x}×{CORRIDOR_WIDTH + step_y} olmalı"
        )
    extra_x = width - (CORRIDOR_WIDTH + cols * step_x)
    extra_y = height - (CORRIDOR_WIDTH + rows * step_y)
    return {
        "shelf_columns": cols,
        "shelf_rows": rows,
        "margin_left": CORRIDOR_WIDTH + extra_x // 2,
        "margin_right": CORRIDOR_WIDTH + extra_x - extra_x // 2,
        "margin_top": CORRIDOR_WIDTH + extra_y // 2,
        "margin_bottom": CORRIDOR_WIDTH + extra_y - extra_y // 2,
    }


def warehouse_shelves(width: int, height: int) -> list[tuple[int, int]]:
    """Her rafın sol üst hücresi."""
    lay = warehouse_layout(width, height)
    step_x = SHELF_WIDTH + CORRIDOR_WIDTH
    step_y = SHELF_HEIGHT + CORRIDOR_WIDTH
    return [
        (lay["margin_left"] + i * step_x, lay["margin_top"] + j * step_y)
        for j in range(lay["shelf_rows"])
        for i in range(lay["shelf_columns"])
    ]


def _warehouse_map(width: int, height: int) -> _Map:
    lay = warehouse_layout(width, height)
    obstacles = {
        (x0 + dx, y0 + dy)
        for x0, y0 in warehouse_shelves(width, height)
        for dx in range(SHELF_WIDTH)
        for dy in range(SHELF_HEIGHT)
    }
    grid = Grid(width=width, height=height, rows=_rows_from_obstacles(width, height, obstacles))
    params = {
        "width": width,
        "height": height,
        "shelf_width": SHELF_WIDTH,
        "shelf_height": SHELF_HEIGHT,
        "corridor_width": CORRIDOR_WIDTH,
        **lay,
        "margin_rule": "artan pay iki kenara bölünür; küçük yarı sol/üst, büyük yarı sağ/alt",
    }
    return _Map(grid, params, 1)


def bottleneck_layout(width: int, height: int) -> dict[str, int]:
    if width < 3:
        raise GenerationParameterError("bottleneck için genişlik en az 3 olmalı")
    return {"wall_x": width // 2, "door_y": height // 2, "pocket_count": 0}


def _bottleneck_map(width: int, height: int) -> _Map:
    lay = bottleneck_layout(width, height)
    obstacles = {(lay["wall_x"], y) for y in range(height) if y != lay["door_y"]}
    grid = Grid(width=width, height=height, rows=_rows_from_obstacles(width, height, obstacles))
    params = {
        "width": width,
        "height": height,
        **lay,
        "left_room_width": lay["wall_x"],
        "right_room_width": width - lay["wall_x"] - 1,
        "direction_rule": "çift kimlik sol→sağ, tek kimlik sağ→sol",
    }
    return _Map(grid, params, 1)


# ---- ajan yerleşimi ---------------------------------------------------------


def _place_uniform(rng: random.Random, grid: Grid, n: int) -> list[tuple[Cell, Cell]]:
    free = list(grid.free_cells())
    if 2 * n > len(free):
        raise GenerationError(f"{n} ajan için {2 * n} ayrık hücre gerekiyor, serbest hücre {len(free)}")
    picks = rng.sample(free, 2 * n)
    return list(zip(picks[:n], picks[n:]))


def _place_bottleneck(rng: random.Random, grid: Grid, n: int, wall_x: int,
                      last_x: int | None = None) -> list[tuple[Cell, Cell]]:
    left = [c for c in grid.free_cells() if c[0] < wall_x]
    right = [c for c in grid.free_cells() if c[0] > (wall_x if last_x is None else last_x)]
    left_to_right = [i for i in range(n) if i % 2 == 0]
    right_to_left = [i for i in range(n) if i % 2 == 1]
    # Her odada: oradan çıkanların başlangıçları + oraya gelenlerin hedefleri.
    need = len(left_to_right) + len(right_to_left)
    if need > len(left) or need > len(right):
        raise GenerationError(f"{n} ajan için odalarda yeterli serbest hücre yok")
    left_pick = rng.sample(left, need)
    right_pick = rng.sample(right, need)
    placement: dict[int, tuple[Cell, Cell]] = {}
    # Her odada hedefler, o odadan çıkan ajanların başlangıçlarından sonra gelir.
    for j, i in enumerate(left_to_right):
        placement[i] = (left_pick[j], right_pick[len(right_to_left) + j])
    for j, i in enumerate(right_to_left):
        placement[i] = (right_pick[j], left_pick[len(left_to_right) + j])
    return [placement[i] for i in range(n)]


# ---- senaryo ve küme --------------------------------------------------------


PARAMETRIC_TYPES = (*MAP_TYPES, "maze", "multi_room")


def _parametric(kind, n, map_seed, agent_seed, w, h, ratio, opts):
    from mapf.generation import layouts

    if kind not in PARAMETRIC_TYPES:
        raise GenerationParameterError(f"Bilinmeyen harita: {kind}")
    _require_int(n, "agent_count", 1)
    _require_int(map_seed, "map_seed", 0)
    _require_int(agent_seed, "agent_seed", 0)
    _require_int(w, "width", 5)
    _require_int(h, "height", 5)
    rng = random.Random(map_seed)
    placement = random.Random(agent_seed)
    try:
        if kind == "random":
            ratio = rng.choice([0.1, 0.2, 0.3]) if ratio is None else ratio
            layouts.probability(ratio, "obstacle_ratio")
            grid, params = layouts.random_layout(w, h, rng, opts, ratio, obstacle_count(w*h, ratio))
        else:
            if ratio is not None:
                raise ValueError("obstacle_ratio yalnız random için kullanılabilir")
            grid, params = layouts.BUILDERS[kind](w, h, rng, opts)
        if kind == "bottleneck":
            x = params["wall_x"]
            last = x + params["corridor_length"] - 1
            if "placement_width" in opts:
                band = layouts.integer(opts.pop("placement_width"), 1, min(x, w-last-1), "placement_width")
                params["placement_width"] = band
                x, last = band, w-band-1
        if opts:
            raise ValueError(f"Geçersiz parametreler: {sorted(opts)}")
    except ValueError as exc:
        raise GenerationParameterError(str(exc)) from exc
    if not free_space_connected(grid):
        raise GenerationError("Serbest alan bağlı değil")
    if kind == "bottleneck":
        pairs = _place_bottleneck(placement, grid, n, x, last)
    else:
        pairs = _place_uniform(placement, grid, n)
    agents = tuple(Agent(i, start, goal) for i, (start, goal) in enumerate(pairs))
    geometry = hashlib.sha256("\n".join(grid.rows).encode()).hexdigest()
    metadata = dict(name=GENERATOR_NAME, version="2.0.0", map_type=kind, agent_count=n,
                    map_seed=map_seed, agent_seed=agent_seed, geometry_sha256=geometry,
                    parameters=dict(width=w, height=h, **params),
                    actual_obstacle_ratio=1-grid.num_free()/(w*h))
    digest = hashlib.sha256(json.dumps(metadata, sort_keys=True).encode()).hexdigest()[:12]
    scenario = Scenario(f"{kind}-a{n:02d}-m{map_seed}-p{agent_seed}-{digest}", grid, agents, metadata)
    errors = check_scenario(scenario)
    if errors:
        raise GenerationError(str(errors))
    return scenario


def generate_scenario(
    map_type: str,
    agent_count: int,
    seed: int | None = None,
    *,
    map_seed: int | None = None,
    agent_seed: int | None = None,
    width: int = WIDTH,
    height: int = HEIGHT,
    obstacle_ratio: float | None = None,
    max_attempts: int = DEFAULT_MAX_ATTEMPTS,
    **layout,
) -> Scenario:
    """Eski seed ya da bağımsız map_seed ve agent_seed ile senaryo üretir.

    İki tohumlu modda aile parametreleri için docs/g-031/README.md dosyasına bakın.
    """
    if map_seed is not None or agent_seed is not None:
        if seed is not None or max_attempts != DEFAULT_MAX_ATTEMPTS:
            raise GenerationParameterError("İki tohumlu kullanımda seed ve max_attempts seçilmez")
        return _parametric(map_type, agent_count, map_seed, agent_seed, width, height, obstacle_ratio, layout)
    if layout:
        raise GenerationParameterError("Harita seçenekleri map_seed ve agent_seed gerektirir")
    if obstacle_ratio is None:
        obstacle_ratio = OBSTACLE_RATIO
    if map_type not in MAP_TYPES:
        raise GenerationParameterError(f"map_type {MAP_TYPES} içinden olmalı, bulunan: {map_type!r}")
    _require_int(agent_count, "agent_count", 1)
    _require_int(seed, "seed", 0)
    _require_int(width, "width", 1)
    _require_int(height, "height", 1)
    _require_int(max_attempts, "max_attempts", 1)

    rng = random.Random(seed)
    if map_type == "random":
        built = _random_map(rng, width, height, obstacle_ratio, max_attempts)
        pairs = _place_uniform(rng, built.grid, agent_count)
        placement_rule = "2n ayrık serbest hücre örneklenir; ilk n başlangıç, son n hedef"
    elif map_type == "warehouse":
        built = _warehouse_map(width, height)
        pairs = _place_uniform(rng, built.grid, agent_count)
        placement_rule = "2n ayrık koridor hücresi örneklenir; ilk n başlangıç, son n hedef"
    else:
        built = _bottleneck_map(width, height)
        pairs = _place_bottleneck(rng, built.grid, agent_count, built.parameters["wall_x"])
        placement_rule = "başlangıç bir odada, hedef karşı odada; tüm başlangıç/hedef hücreleri ayrık"

    grid = built.grid
    obstacles = width * height - grid.num_free()
    agents = tuple(Agent(id=i, start=s, goal=g) for i, (s, g) in enumerate(pairs))
    parameters = {**built.parameters, "agent_placement": placement_rule}
    sid = scenario_id(map_type, agent_count, seed)
    scenario = Scenario(
        id=sid,
        grid=grid,
        agents=agents,
        generator={
            "name": GENERATOR_NAME,
            "version": GENERATOR_VERSION,
            "map_type": map_type,
            "agent_count": agent_count,
            "seed": seed,
            "parameters": parameters,
            "obstacle_cells": obstacles,
            "actual_obstacle_ratio": obstacles / (width * height),
            "map_attempts": built.attempts,
        },
        extra={
            "description": (
                f"G-018 {map_type} haritası, {agent_count} ajan, tohum {seed}. "
                "V1–V3 geçerli; çok ajanlı çözülebilirlik garanti edilmez."
            )
        },
    )
    errors = check_scenario(scenario)
    if errors:  # Yerleşim kuralları bunu engeller; olursa sessizce geçilmez.
        raise GenerationError(f"{sid} geçersiz üretildi: {errors}")
    return scenario


def scenario_bytes(scenario: Scenario) -> bytes:
    """Kaydedilen dosya içeriği. Satır sonu her işletim sisteminde ``\\n``."""
    text = json.dumps(scenario.to_dict(), ensure_ascii=False, indent=2) + "\n"
    return text.encode("utf-8")


def build_suite(output_dir: str = DEFAULT_OUTPUT_DIR) -> dict[str, bytes]:
    """27 senaryoyu ve manifesti bellekte üretir: ``{depo köküne göre yol: bayt}``.

    Sıra: harita türü, ajan sayısı, tohum. Saat bilgisi içermez.
    """
    prefix = output_dir.strip("/").replace("\\", "/")
    files: dict[str, bytes] = {}
    rows = []
    for map_type in MAP_TYPES:
        for agent_count in AGENT_COUNTS:
            for seed in SEEDS:
                scen = generate_scenario(map_type, agent_count, seed)
                data = scenario_bytes(scen)
                path = f"{prefix}/{scen.id}.json"
                files[path] = data
                gen = scen.generator or {}
                rows.append(
                    {
                        "scenario_id": scen.id,
                        "path": path,
                        "sha256": hashlib.sha256(data).hexdigest(),
                        "map_type": map_type,
                        "agent_count": agent_count,
                        "seed": seed,
                        "generator_version": GENERATOR_VERSION,
                        "parameters": gen["parameters"],
                        "actual_obstacle_ratio": gen["actual_obstacle_ratio"],
                    }
                )
    manifest = {"schema_version": MANIFEST_SCHEMA_VERSION, "scenarios": rows}
    files[f"{prefix}/{MANIFEST_NAME}"] = (
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    ).encode("utf-8")
    return files


def write_suite(repo_root: str | Path, output_dir: str = DEFAULT_OUTPUT_DIR) -> dict[str, bytes]:
    """Kümeyi üretip ``repo_root`` altına yazar; yazılan dosyaları döndürür."""
    files = build_suite(output_dir)
    root = Path(repo_root)
    for rel, data in files.items():
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    return files


def check_suite(repo_root: str | Path, output_dir: str = DEFAULT_OUTPUT_DIR) -> list[str]:
    """Diskteki küme yeniden üretimle bayt bayt aynı mı? Farkları listeler."""
    root = Path(repo_root)
    expected = build_suite(output_dir)
    problems = []
    for rel, data in expected.items():
        target = root / rel
        if not target.exists():
            problems.append(f"eksik: {rel}")
        elif target.read_bytes() != data:
            problems.append(f"farklı: {rel}")
    on_disk = {p.relative_to(root).as_posix() for p in (root / output_dir).glob("*.json")}
    for extra in sorted(on_disk - set(expected)):
        problems.append(f"fazla: {extra}")
    return problems
