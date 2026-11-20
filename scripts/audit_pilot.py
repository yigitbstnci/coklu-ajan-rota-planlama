"""G-020 pilot kayıtlarını ve ham rotaları planlayıcı çağırmadan denetler."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mapf.core import status  # noqa: E402
from mapf.core.scenario import Scenario, check_scenario  # noqa: E402
from mapf.experiments.execute import (  # noqa: E402
    CSV_COLUMNS,
    METADATA_NAME,
    RECORD_SCHEMA_VERSION,
    RUNS_DIR,
    SUMMARY_NAME,
    verify_output,
)
from mapf.experiments.matrix import (  # noqa: E402
    DEFAULT_HEURISTIC,
    DEFAULT_PP_PRIORITY,
    DEFAULT_TIME_LIMIT_S,
    METHODS,
    PILOT_SCENARIOS,
    RunSpec,
    method_options,
    run_id,
    scenario_from_bytes,
    sha256_bytes,
)
from mapf.validate import plan_from_dict, validate  # noqa: E402

DELIVERY_PATH = "docs/hafta-10/kanit/g-020-pilot"
EXPECTED_COSTS = {"S-001": (9, 5), "S-001-K": (8, 5)}
RUN_IDS = tuple(run_id("pilot", Path(path).stem, method) for path in PILOT_SCENARIOS for method in METHODS)
RUN_PATHS = {rid: f"{RUNS_DIR}/{rid}.json" for rid in RUN_IDS}
# Duvar saati denetiminin örneklenmesi için 10 ms. G-005'in planlama bütçesi 30 s.
TIME_TOLERANCE_S = 0.01


class AuditError(Exception):
    """Pilot kanıtı kabul koşulunu karşılamıyor."""


def _git(*args: str, context: str) -> bytes:
    try:
        return subprocess.run(
            ["git", "--no-replace-objects", *args],
            cwd=REPO_ROOT,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
            capture_output=True,
            check=True,
            timeout=10,
        ).stdout
    except (OSError, subprocess.SubprocessError) as exc:
        raise AuditError(f"{context}: Git verisi okunamadı ({' '.join(args)})") from exc


def _check_commit(commit: Any, context: str) -> None:
    if not isinstance(commit, str) or re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", commit) is None:
        raise AuditError(f"{context}: tam Git commit kimliği gerekli")
    if _git("cat-file", "-t", commit, context=context) != b"commit\n":
        raise AuditError(f"{context}: {commit} bir Git commit'i değil")


def _read_object(path: Path) -> dict[str, Any]:
    def unique_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise AuditError(f"{path.name}: tekrarlanan JSON anahtarı {key!r}")
            result[key] = value
        return result

    try:
        value = json.loads(path.read_bytes(), object_pairs_hook=unique_keys)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise AuditError(f"{path.name}: geçersiz JSON ({exc})") from exc
    if not isinstance(value, dict):
        raise AuditError(f"{path.name}: JSON nesnesi gerekli")
    if type(value.get("schema_version")) is not int or value["schema_version"] != RECORD_SCHEMA_VERSION:
        raise AuditError(f"{path.name}: schema_version {RECORD_SCHEMA_VERSION} bekleniyordu")
    return value


def _check_files(out: Path) -> list[str]:
    raw_dir = out / RUNS_DIR
    if not raw_dir.is_dir() or raw_dir.is_symlink():
        raise AuditError(f"{RUNS_DIR}/ dizini eksik veya sembolik bağlantı")
    files = [METADATA_NAME, SUMMARY_NAME, *sorted(RUN_PATHS.values())]
    for name in files:
        path = out / name
        if not path.is_file() or path.is_symlink():
            raise AuditError(f"{name}: kanıt dosyası eksik veya sembolik bağlantı")
    observed = {p.relative_to(out).as_posix() for p in (*out.iterdir(), *raw_dir.iterdir())}
    if observed != {*files, RUNS_DIR}:
        raise AuditError(f"Beklenmeyen kanıt yolları: {sorted(observed - set(files) - {RUNS_DIR})}")

    # verify_output CSV'deki raw_json yolunu açar. Önce alanı sabit koşu yollarına bağla.
    with (out / SUMMARY_NAME).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != list(CSV_COLUMNS):
            raise AuditError(f"{SUMMARY_NAME}: sütun başlıkları uyuşmuyor")
        rows = list(reader)
    for row in rows:
        if None in row or None in row.values() or row["raw_json"] != RUN_PATHS.get(row["run_id"]):
            raise AuditError(f"{SUMMARY_NAME}: {row['run_id']!r} için satır veya raw_json yolu hatalı")
    return files


def _check_metadata(metadata: dict[str, Any], expected_commit: str | None) -> str:
    if metadata.get("status") != "tamamlandi" or metadata["error"] is not None:
        raise AuditError("metadata.json: pilot başarıyla tamamlanmış görünmüyor")
    if not isinstance(metadata["experiment_id"], str) or not metadata["experiment_id"].strip():
        raise AuditError("metadata.json: deney kimliği eksik")
    completed = metadata["completed_runs"]
    planned = [spec["run_id"] for spec in metadata["planned_runs"]]
    for name, ids in (("planned_runs", planned), ("completed_runs", completed)):
        if not isinstance(ids, list) or len(ids) != len(RUN_PATHS) or set(ids) != set(RUN_PATHS):
            raise AuditError(f"metadata.json: {name} altı benzersiz pilot koşusunu içermeli")
    settings = metadata["settings"]
    if (
        settings["execution"] != "tek makine, sırayla, paralel koşu yok"
        or settings["default_heuristic"] != DEFAULT_HEURISTIC
        or settings["default_pp_priority"] != DEFAULT_PP_PRIORITY
        or settings["time_limits_s"] != [DEFAULT_TIME_LIMIT_S]
        or metadata["manifest"] is not None
    ):
        raise AuditError("metadata.json: G-005 pilot ayarları uyuşmuyor")
    environment = metadata["environment"]
    if not all(environment.get(key) for key in ("os", "machine", "cpu_model", "ram_bytes", "python_version")):
        raise AuditError("metadata.json: G-005 üretim ortamı alanları eksik")
    git = environment["git"]
    commit = git["commit"]
    if git["dirty"] is not False or git["changed_files"] != []:
        raise AuditError("metadata.json: üretim çalışma ağacı temiz görünmüyor")
    if expected_commit is not None and commit != expected_commit:
        raise AuditError(f"üretim commit'i uyuşmuyor: beklenen {expected_commit}, metadata {commit}")
    _check_commit(commit, "üretim commit'i")
    return commit


def _load_scenarios(commit: str) -> dict[str, tuple[Scenario, str, str]]:
    scenarios = {}
    for path in PILOT_SCENARIOS:
        data = _git("cat-file", "blob", f"{commit}:{path}", context=f"üretim commit'i {path}")
        scenario = scenario_from_bytes(data)
        errors = check_scenario(scenario)
        if errors or scenario.id != Path(path).stem or scenario.known_unsolvable != (scenario.id == "S-002-koridor"):
            raise AuditError(f"üretim commit'i {path}: pilot senaryosu veya etiketi geçersiz ({errors})")
        scenarios[scenario.id] = (scenario, path, sha256_bytes(data))
    return scenarios


def _check_timing_and_counters(record: dict[str, Any], method: str) -> None:
    result = record["result"]
    stats = result["stats"]
    planning = record["planning_time_s"]
    runner = record["runner_wall_time_s"]
    outer = record["outer_wall_time_s"]
    times = {
        "planning_time_s": planning,
        "runner_wall_time_s": runner,
        "outer_wall_time_s": outer,
        "stats.runtime_s": stats["runtime_s"],
        "result.wall_time_s": result["wall_time_s"],
    }
    for name, seconds in times.items():
        if type(seconds) not in (int, float) or not 0 <= seconds < math.inf:
            raise AuditError(f"{name}: sonlu ve negatif olmayan süre gerekli")
    if planning != stats["runtime_s"] or runner != result["wall_time_s"]:
        raise AuditError("planning_time_s / stats.runtime_s veya runner_wall_time_s / result.wall_time_s farklı")
    if not planning <= runner <= outer:
        raise AuditError("süre sıralaması geçersiz: planning_time_s ≤ runner_wall_time_s ≤ outer_wall_time_s")
    if planning > DEFAULT_TIME_LIMIT_S + TIME_TOLERANCE_S:
        raise AuditError(f"planlama süre sınırı aşıldı ({planning} s)")
    if result["status"] == status.ZAMAN_ASIMI and planning < DEFAULT_TIME_LIMIT_S - TIME_TOLERANCE_S:
        raise AuditError(f"planlama süre sınırına ulaşmadan ZAMAN_ASIMI kaydedilmiş ({planning} s)")

    counters = ["low_level_expanded", "low_level_generated", "low_level_calls"]
    if method == "cbs":
        counters.extend(("high_level_nodes", "high_level_generated"))
    elif stats.get("high_level_nodes") is not None or stats.get("high_level_generated") is not None:
        raise AuditError("PP üst seviye sayaçları boş olmalı")
    for name in counters:
        if type(stats.get(name)) is not int or stats[name] < 0:
            raise AuditError(f"{name}: negatif olmayan tam sayı gerekli")
    if stats["low_level_expanded"] > stats["low_level_generated"]:
        raise AuditError("low_level_expanded, low_level_generated değerini aşıyor")
    if method == "cbs":
        expanded, generated = stats["high_level_nodes"], stats["high_level_generated"]
        if expanded > generated:
            raise AuditError("high_level_nodes, high_level_generated değerini aşıyor")
        if result["status"] == status.COZULDU and expanded == generated:
            raise AuditError("CBS çatışmasız son düğüm üretildiğinde genişletme sayacına eklenmez")


def _check_result(record: dict[str, Any], scenario: Scenario, method: str) -> str:
    result = record["result"]
    if result["scenario"] != scenario.id or result["planner"] != method:
        raise AuditError("ham sonuçtaki senaryo veya yöntem kimliği uyuşmuyor")
    if result["known_unsolvable"] is not scenario.known_unsolvable:
        raise AuditError("known_unsolvable üretim senaryosuyla uyuşmuyor")
    run_status = result["status"]
    allowed = (status.COZUM_BULUNAMADI, status.ZAMAN_ASIMI) if scenario.known_unsolvable else (status.COZULDU,)
    if (
        run_status not in allowed
        or result["planner_status"] != run_status
        or result["error"] is not None
        or result["scenario_errors"] is not None
    ):
        raise AuditError(f"koşu durumu veya hata kaydı kabul edilemez ({run_status!r})")
    _check_timing_and_counters(record, method)

    label = str(scenario.known_unsolvable).lower()
    if run_status != status.COZULDU:
        if any(result[name] is not None for name in ("plan", "soc", "makespan", "validation")):
            raise AuditError("başarısız koşuda plan ve maliyet alanları boş olmalı")
        return f"{run_status}, known_unsolvable={label}, plan ve maliyet boş"

    plan = plan_from_dict(result["plan"])
    report = validate(scenario, plan)
    if not report.valid:
        violations = ", ".join(v.kind for v in report.violations)
        raise AuditError(f"bağımsız rota doğrulaması başarısız ({violations})")

    # Doğrulayıcının ileri taramasından bağımsız olarak sondaki hedef dizisini çıkar.
    arrivals = {}
    for agent in scenario.agents:
        t = len(plan[agent.id]) - 1
        while t > 0 and plan[agent.id][t - 1] == agent.goal:
            t -= 1
        arrivals[agent.id] = t
    cost = (sum(arrivals.values()), max(arrivals.values()))
    stored_cost = (result["soc"], result["makespan"])
    if (
        any(type(value) is not int for value in stored_cost)
        or cost != stored_cost
        or cost != (report.soc, report.makespan)
        or cost != EXPECTED_COSTS[scenario.id]
    ):
        raise AuditError(f"SoC/makespan uyuşmuyor: ham {stored_cost}, kalıcı varış hesabı {cost}")
    if result["validation"] != report.to_dict() or result["validation"]["valid"] is not True:
        raise AuditError("ham validation kaydı bağımsız doğrulama sonucuyla uyuşmuyor")
    return (
        f"{run_status}, known_unsolvable={label}, "
        f"SoC/makespan={cost[0]}/{cost[1]}, kalıcı varışlar {arrivals}"
    )


def audit_pilot(out: Path, production_commit: str | None, delivery_commit: str | None) -> list[str]:
    """Salt okunur denetim. Başarılıysa kanıt özetini, aksi durumda hata verir."""
    files = _check_files(out)
    metadata = _read_object(out / METADATA_NAME)
    commit = _check_metadata(metadata, production_commit)
    scenarios = _load_scenarios(commit)
    records = {run_id: _read_object(out / path) for run_id, path in RUN_PATHS.items()}
    problems = verify_output(out)
    if problems:
        raise AuditError("\n".join(problems))

    lines = [f"Üretim commit'i: {commit}"]
    for scenario, path, digest in scenarios.values():
        for method in METHODS:
            rid = run_id("pilot", scenario.id, method)
            record = records[rid]
            expected = RunSpec(
                rid, "pilot", method, scenario.id, path, digest, DEFAULT_TIME_LIMIT_S,
                method_options(method), agent_count=len(scenario.agents),
            )
            try:
                if record["metadata_file"] != METADATA_NAME:
                    raise AuditError("metadata_file bağlantısı uyuşmuyor")
                if record["spec"]["scenario_sha256"] != digest:
                    raise AuditError(f"SHA-256 uyuşmazlığı: üretim commit'indeki {path} = {digest}")
                if record["spec"] != expected.to_dict():
                    raise AuditError("koşu girdisi üretim senaryosu veya G-005 ayarlarıyla uyuşmuyor")
                lines.append(f"{rid}: {_check_result(record, scenario, method)}")
            except (AuditError, KeyError, ValueError, TypeError) as exc:
                raise AuditError(f"{rid}: {exc}") from exc

    if delivery_commit is not None:
        _check_commit(delivery_commit, "teslim commit'i")
        lines.append(f"Teslim commit'i: {delivery_commit} (8/8 dosya eşleşti)")
    for name in files:
        data = (out / name).read_bytes()
        if delivery_commit is not None:
            archived = _git("cat-file", "blob", f"{delivery_commit}:{DELIVERY_PATH}/{name}", context="teslim commit'i")
            if data != archived:
                raise AuditError(f"teslim commit'i {delivery_commit} ile {name} baytları uyuşmuyor")
        lines.append(f"SHA-256 {sha256_bytes(data)}  {name}")
    lines.append("Denetim başarılı: 6/6 koşu ve 4/4 ham rota doğrulandı.")
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="G-020 kanıt dizini")
    parser.add_argument("--production-commit", help="metadata ile eşleşmesi beklenen tam üretim commit'i")
    parser.add_argument("--delivery-commit", help=f"dosyaları {DELIVERY_PATH} altında sabitleyen tam teslim commit'i")
    args = parser.parse_args(argv)
    try:
        print("\n".join(audit_pilot(args.directory, args.production_commit, args.delivery_commit)))
    except (AuditError, OSError, ValueError, KeyError, TypeError, csv.Error) as exc:
        print(f"Pilot denetimi başarısız: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
