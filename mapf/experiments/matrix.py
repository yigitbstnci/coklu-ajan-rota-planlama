"""G-005 deney matrisi: G-018 manifestinin denetimi ve koşu listesi.

Matris: pilot 3 senaryo × 2 yöntem = 6, ana 27 senaryo × 2 yöntem = 54, toplam 60.
S-003-cep bu matriste yoktur (G-007 araştırma örneği).

Manifest sözleşmesi (G-018 / #46): ``schema_version: 1`` ve ``scenarios`` listesi;
her satırda ``scenario_id``, depo köküne göre ``path``, ``sha256``, ``map_type``,
``agent_count``, ``seed``, ``generator_version``, ``parameters``,
``actual_obstacle_ratio``. SHA-256 dosya baytları üzerinden hesaplanır.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any

from mapf.core.scenario import Scenario, ScenarioFormatError

PILOT_SCENARIOS: tuple[str, ...] = (
    "scenarios/S-001.json",
    "scenarios/S-001-K.json",
    "scenarios/S-002-koridor.json",
)
METHODS: tuple[str, ...] = ("pp", "cbs")
GROUPS: tuple[str, ...] = ("pilot", "main")
MAIN_MAP_TYPES: tuple[str, ...] = ("random", "warehouse", "bottleneck")
MAIN_AGENT_COUNTS: tuple[int, ...] = (2, 4, 8)
MAIN_SEEDS: tuple[int, ...] = (11, 22, 33)

DEFAULT_MANIFEST = "scenarios/generated/manifest.json"
DEFAULT_TIME_LIMIT_S = 30.0
DEFAULT_HEURISTIC = "manhattan"
DEFAULT_PP_PRIORITY = "id"
MANIFEST_SCHEMA_VERSION = 1
MANIFEST_FIELDS: tuple[str, ...] = (
    "scenario_id",
    "path",
    "sha256",
    "map_type",
    "agent_count",
    "seed",
    "generator_version",
    "parameters",
    "actual_obstacle_ratio",
)


class ExperimentError(Exception):
    """Deney başlatılamaz veya sürdürülemez (eksik planlayıcı, hash uyuşmazlığı, dolu çıktı dizini...)."""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def scenario_from_bytes(data: bytes) -> Scenario:
    """Dosya baytlarından senaryo. Biçim hatası ``ScenarioFormatError`` olur."""
    try:
        obj = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ScenarioFormatError(f"geçersiz JSON: {exc}") from exc
    if not isinstance(obj, dict):
        raise ScenarioFormatError("en dış öğe bir JSON nesnesi olmalı")
    return Scenario.from_dict(obj)


def method_options(method: str) -> dict[str, Any]:
    """G-005 sabit ayarları: Manhattan; PP için ajan kimliği sırası."""
    options: dict[str, Any] = {"heuristic": DEFAULT_HEURISTIC}
    if method == "pp":
        options["priority"] = DEFAULT_PP_PRIORITY
    return options


@dataclass(frozen=True)
class RunSpec:
    """Tek koşunun girdisi. Aynı senaryonun iki yöntem koşusu aynı yol ve hash'i taşır."""

    run_id: str
    group: str
    method: str
    scenario_id: str
    scenario_path: str  # depo köküne göre POSIX yolu
    scenario_sha256: str
    time_limit_s: float
    options: dict[str, Any] = field(default_factory=dict, compare=False)
    map_type: str | None = None
    agent_count: int | None = None
    seed: int | None = None
    generator_version: str | None = None
    generator_parameters: dict[str, Any] | None = field(default=None, compare=False)

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "group": self.group,
            "method": self.method,
            "scenario_id": self.scenario_id,
            "scenario_path": self.scenario_path,
            "scenario_sha256": self.scenario_sha256,
            "time_limit_s": self.time_limit_s,
            "options": dict(self.options),
            "map_type": self.map_type,
            "agent_count": self.agent_count,
            "seed": self.seed,
            "generator_version": self.generator_version,
            "generator_parameters": self.generator_parameters,
        }


def run_id(group: str, scenario_id: str, method: str) -> str:
    return f"{group}-{scenario_id}-{method}"


def _resolve(repo_root: Path, rel: str, what: str) -> Path:
    pure = PurePosixPath(rel)
    if pure.is_absolute() or ".." in pure.parts or "\\" in rel:
        raise ExperimentError(f"{what}: yol depo köküne göre göreli POSIX yolu olmalı: {rel!r}")
    path = repo_root / Path(*pure.parts)
    if not path.is_file():
        raise ExperimentError(f"{what}: dosya bulunamadı: {rel}")
    return path


def load_manifest(repo_root: str | Path, manifest_path: str = DEFAULT_MANIFEST) -> list[dict[str, Any]]:
    """G-018 manifestini okur ve sözleşmeye göre denetler. Hata varsa ``ExperimentError``.

    Denetimler: şema sürümü, zorunlu alanlar, 3×3×3 birleşimin eksiksiz/tekrarsız olması,
    yolun depo içinde ve mevcut olması, SHA-256'nın dosya baytlarıyla eşleşmesi,
    dosyadaki ``id`` ve ajan sayısının manifestle uyuşması.
    """
    root = Path(repo_root)
    mpath = root / manifest_path
    if not mpath.is_file():
        raise ExperimentError(
            f"G-018 manifesti bulunamadı: {manifest_path}. Ana grup için manifest gerekli; "
            "yalnızca pilot için --group pilot kullanılabilir."
        )
    try:
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ExperimentError(f"{manifest_path}: geçersiz JSON: {exc}") from exc
    if not isinstance(manifest, dict) or manifest.get("schema_version") != MANIFEST_SCHEMA_VERSION:
        raise ExperimentError(f"{manifest_path}: schema_version {MANIFEST_SCHEMA_VERSION} bekleniyordu")
    rows = manifest.get("scenarios")
    if not isinstance(rows, list):
        raise ExperimentError(f"{manifest_path}: 'scenarios' liste olmalı")

    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    seen_combos: set[tuple[str, int, int]] = set()
    for i, row in enumerate(rows):
        where = f"{manifest_path} satır {i}"
        if not isinstance(row, dict):
            raise ExperimentError(f"{where}: nesne olmalı")
        missing = [f for f in MANIFEST_FIELDS if f not in row]
        if missing:
            raise ExperimentError(f"{where}: eksik alan(lar): {missing}")
        sid, rel = row["scenario_id"], row["path"]
        combo = (row["map_type"], row["agent_count"], row["seed"])
        if row["map_type"] not in MAIN_MAP_TYPES:
            raise ExperimentError(f"{where}: bilinmeyen map_type {row['map_type']!r}")
        for seen, key, name in ((seen_ids, sid, "scenario_id"), (seen_paths, rel, "path")):
            if key in seen:
                raise ExperimentError(f"{where}: tekrar eden {name}: {key}")
            seen.add(key)
        if combo in seen_combos:
            raise ExperimentError(f"{where}: tekrar eden birleşim {combo}")
        seen_combos.add(combo)

        path = _resolve(root, rel, where)
        data = path.read_bytes()
        actual = sha256_bytes(data)
        if actual != row["sha256"]:
            raise ExperimentError(
                f"{where}: SHA-256 uyuşmazlığı {rel}: manifest {row['sha256']}, dosya {actual}. "
                "Senaryo değişmiş; koşu başlatılmadı."
            )
        try:
            scen = scenario_from_bytes(data)
        except ScenarioFormatError as exc:
            raise ExperimentError(f"{where}: {rel} okunamadı: {exc}") from exc
        if scen.id != sid:
            raise ExperimentError(f"{where}: dosyadaki id {scen.id!r}, manifestte {sid!r}")
        if len(scen.agents) != row["agent_count"]:
            raise ExperimentError(
                f"{where}: dosyada {len(scen.agents)} ajan, manifestte agent_count {row['agent_count']}"
            )

    expected = {(m, n, s) for m in MAIN_MAP_TYPES for n in MAIN_AGENT_COUNTS for s in MAIN_SEEDS}
    if seen_combos != expected:
        lacking = sorted(expected - seen_combos)
        extra = sorted(seen_combos - expected)
        raise ExperimentError(f"{manifest_path}: G-005 birleşimleri uyuşmuyor; eksik {lacking}, fazla {extra}")
    return rows


def build_matrix(
    repo_root: str | Path,
    *,
    manifest_path: str = DEFAULT_MANIFEST,
    methods: tuple[str, ...] = METHODS,
    groups: tuple[str, ...] = GROUPS,
    time_limit_s: float = DEFAULT_TIME_LIMIT_S,
) -> list[RunSpec]:
    """Koşu listesini sırayla üretir: önce pilot, sonra ana grup; her senaryoda yöntemler art arda."""
    unknown = [g for g in groups if g not in GROUPS]
    if unknown:
        raise ExperimentError(f"Bilinmeyen grup: {unknown}; seçenekler: {list(GROUPS)}")
    if not methods:
        raise ExperimentError("En az bir yöntem seçilmeli")
    if time_limit_s < 0:
        raise ExperimentError("Süre sınırı negatif olamaz")
    root = Path(repo_root)
    specs: list[RunSpec] = []

    if "pilot" in groups:
        for rel in PILOT_SCENARIOS:
            data = _resolve(root, rel, "pilot").read_bytes()
            try:
                scen = scenario_from_bytes(data)
            except ScenarioFormatError as exc:
                raise ExperimentError(f"pilot {rel} okunamadı: {exc}") from exc
            digest = sha256_bytes(data)
            for m in methods:
                specs.append(
                    RunSpec(
                        run_id=run_id("pilot", scen.id, m),
                        group="pilot",
                        method=m,
                        scenario_id=scen.id,
                        scenario_path=rel,
                        scenario_sha256=digest,
                        time_limit_s=time_limit_s,
                        options=method_options(m),
                        agent_count=len(scen.agents),
                    )
                )

    if "main" in groups:
        for row in load_manifest(root, manifest_path):
            for m in methods:
                specs.append(
                    RunSpec(
                        run_id=run_id("main", row["scenario_id"], m),
                        group="main",
                        method=m,
                        scenario_id=row["scenario_id"],
                        scenario_path=row["path"],
                        scenario_sha256=row["sha256"],
                        time_limit_s=time_limit_s,
                        options=method_options(m),
                        map_type=row["map_type"],
                        agent_count=row["agent_count"],
                        seed=row["seed"],
                        generator_version=row["generator_version"],
                        generator_parameters=row["parameters"],
                    )
                )

    check_matrix(specs)
    return specs


def check_matrix(specs: list[RunSpec]) -> None:
    """Koşu kimlikleri tekrarsız; aynı senaryonun yöntem eşleri aynı yol ve hash'i kullanır."""
    ids = [s.run_id for s in specs]
    if len(set(ids)) != len(ids):
        raise ExperimentError("Tekrar eden koşu kimliği var")
    by_scenario: dict[tuple[str, str], set[tuple[str, str]]] = {}
    for s in specs:
        by_scenario.setdefault((s.group, s.scenario_id), set()).add((s.scenario_path, s.scenario_sha256))
    for key, variants in by_scenario.items():
        if len(variants) != 1:
            raise ExperimentError(f"{key}: yöntem eşleri farklı senaryo dosyası/hash kullanıyor: {variants}")
