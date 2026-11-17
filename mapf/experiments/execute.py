"""Koşuları tek makinede sırayla ``run_scenario`` üzerinden yürütür ve ham sonuçları yazar.

Çıktı dizini düzeni::

    <out>/metadata.json     deney kimliği, komut, ortam, ayarlar, planlanan koşular, durum
    <out>/summary.csv       koşu başına bir satır (G-005 sonuç tablosu alanları)
    <out>/runs/<run_id>.json  ham kayıt: koşu girdisi + RunResult.to_dict() + süreler

Bağlantı: CSV'deki ``run_id`` ve ``raw_json`` ham dosyayı, ham dosyadaki
``experiment_id`` ve ``metadata_file`` metadata'yı gösterir.

Süreler: ``planning_time_s`` = ``planner_result.stats.runtime_s`` (yalnızca planlama).
``runner_wall_time_s`` = ``RunResult.wall_time_s`` (geçerlilik denetimi + planlama + doğrulama).
``outer_wall_time_s`` = dosya okuma, hash ve ayrıştırma dahil koşunun tamamı.
"""

from __future__ import annotations

import csv
import io
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from mapf import runner
from mapf.core import status
from mapf.core.scenario import ScenarioFormatError
from mapf.experiments.environment import collect_environment
from mapf.experiments.matrix import (
    DEFAULT_HEURISTIC,
    DEFAULT_PP_PRIORITY,
    ExperimentError,
    RunSpec,
    check_matrix,
    scenario_from_bytes,
    sha256_bytes,
)
from mapf.runner import RunResult, run_scenario

RECORD_SCHEMA_VERSION = 1
METADATA_NAME = "metadata.json"
SUMMARY_NAME = "summary.csv"
RUNS_DIR = "runs"

CSV_COLUMNS: tuple[str, ...] = (
    "run_id",
    "group",
    "method",
    "scenario_id",
    "scenario_path",
    "scenario_sha256",
    "map_type",
    "agent_count",
    "seed",
    "status",
    "planner_status",
    "known_unsolvable",
    "planning_time_s",
    "runner_wall_time_s",
    "outer_wall_time_s",
    "soc",
    "makespan",
    "low_level_expanded",
    "low_level_generated",
    "low_level_calls",
    "high_level_nodes",
    "high_level_generated",
    "time_limit_s",
    "raw_json",
    "error",
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _dump(obj: Any) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def check_planners(specs: list[RunSpec]) -> None:
    """Seçilen her yöntem ortak ``PLANNERS`` kaydında olmalı; yoksa hiçbir koşu başlamaz."""
    registered = runner.PLANNERS
    missing = sorted({s.method for s in specs if s.method not in registered})
    if missing:
        raise ExperimentError(
            f"Planlayıcı mevcut değil: {', '.join(missing)}. Kayıtlı: {', '.join(sorted(registered))}. "
            "Koşular başlatılmadı; eksik yöntem için sonuç yazılmaz."
        )


def check_hashes(specs: list[RunSpec], repo_root: Path) -> None:
    """Koşudan önce her senaryo dosyasının hash'i koşu girdisiyle eşleşmeli."""
    for path, digest in sorted({(s.scenario_path, s.scenario_sha256) for s in specs}):
        target = repo_root / path
        if not target.is_file():
            raise ExperimentError(f"Senaryo dosyası bulunamadı: {path}")
        actual = sha256_bytes(target.read_bytes())
        if actual != digest:
            raise ExperimentError(
                f"SHA-256 uyuşmazlığı {path}: beklenen {digest}, dosya {actual}. Koşular başlatılmadı."
            )


def prepare_output_dir(out_dir: Path) -> None:
    """Eski çıktı sessizce ezilmez: dizin varsa ve boş değilse hata."""
    if out_dir.exists():
        if not out_dir.is_dir():
            raise ExperimentError(f"Çıktı yolu bir dizin değil: {out_dir}")
        if any(out_dir.iterdir()):
            raise ExperimentError(
                f"Çıktı dizini zaten var ve boş değil: {out_dir}. Eski sonuçlar ezilmez; yeni bir dizin verin."
            )
    (out_dir / RUNS_DIR).mkdir(parents=True, exist_ok=True)


def run_one(spec: RunSpec, repo_root: Path) -> dict[str, Any]:
    """Tek koşu. Dosya bir kez okunur, hash denetlenir, aynı baytlardan senaryo kurulur."""
    started = time.perf_counter()
    data = (repo_root / spec.scenario_path).read_bytes()
    actual = sha256_bytes(data)
    if actual != spec.scenario_sha256:
        raise ExperimentError(
            f"{spec.run_id}: SHA-256 uyuşmazlığı {spec.scenario_path} (beklenen {spec.scenario_sha256}, "
            f"dosya {actual}). Senaryo koşu sırasında değişmiş; deney durduruldu."
        )
    try:
        scenario = scenario_from_bytes(data)
    except ScenarioFormatError as exc:
        # Geçersiz girdi: planlayıcı çalışmaz, başarısız geçerli koşuyla karışmaz.
        result = RunResult(
            scenario_id=spec.scenario_id,
            planner=spec.method,
            status=status.GECERSIZ_SENARYO,
            scenario_errors=[f"Biçim hatası: {exc}"],
        )
    else:
        result = run_scenario(scenario, spec.method, spec.time_limit_s, dict(spec.options))
    outer = time.perf_counter() - started

    pr = result.planner_result
    return {
        "schema_version": RECORD_SCHEMA_VERSION,
        "run_id": spec.run_id,
        "spec": spec.to_dict(),
        "planning_time_s": pr.stats.get("runtime_s") if pr is not None else None,
        "runner_wall_time_s": result.wall_time_s,
        "outer_wall_time_s": outer,
        "result": result.to_dict(),
    }


def csv_row(record: dict[str, Any]) -> dict[str, Any]:
    spec, res = record["spec"], record["result"]
    stats = res.get("stats") or {}
    return {
        "run_id": record["run_id"],
        "group": spec["group"],
        "method": spec["method"],
        "scenario_id": spec["scenario_id"],
        "scenario_path": spec["scenario_path"],
        "scenario_sha256": spec["scenario_sha256"],
        "map_type": spec["map_type"],
        "agent_count": spec["agent_count"],
        "seed": spec["seed"],
        "status": res["status"],
        "planner_status": res["planner_status"],
        "known_unsolvable": res["known_unsolvable"],
        "planning_time_s": record["planning_time_s"],
        "runner_wall_time_s": record["runner_wall_time_s"],
        "outer_wall_time_s": record["outer_wall_time_s"],
        "soc": res["soc"],
        "makespan": res["makespan"],
        "low_level_expanded": stats.get("low_level_expanded"),
        "low_level_generated": stats.get("low_level_generated"),
        "low_level_calls": stats.get("low_level_calls"),
        "high_level_nodes": stats.get("high_level_nodes"),
        "high_level_generated": stats.get("high_level_generated"),
        "time_limit_s": spec["time_limit_s"],
        "raw_json": f"{RUNS_DIR}/{record['run_id']}.json",
        "error": res["error"],
    }


def _csv_value(value: Any) -> str:
    if value is None:
        return ""  # boş: uygulanamaz veya doğrulanmış plan yok; asla 0 değil
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _csv_line(row: dict[str, Any]) -> str:
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerow([_csv_value(row[c]) for c in CSV_COLUMNS])
    return buf.getvalue()


def execute(
    specs: list[RunSpec],
    repo_root: str | Path,
    out_dir: str | Path,
    *,
    command: list[str] | None = None,
    manifest: dict[str, Any] | None = None,
    progress: Callable[[dict[str, Any]], None] | None = None,
) -> Path:
    """Koşuları sırayla yürütür. Ön denetimler (planlayıcı, hash, çıktı dizini) koşudan önce yapılır."""
    root = Path(repo_root)
    out = Path(out_dir)
    if not specs:
        raise ExperimentError("Koşu listesi boş")
    check_matrix(specs)
    check_planners(specs)
    check_hashes(specs, root)
    env = collect_environment(root)  # çıktı yazılmadan önce: kirli alan bilgisi deneyin kendisini içermez
    prepare_output_dir(out)

    metadata: dict[str, Any] = {
        "schema_version": RECORD_SCHEMA_VERSION,
        "experiment_id": out.name,
        "status": "calisiyor",
        "started_at_utc": _utc_now(),
        "finished_at_utc": None,
        "command": command,
        "environment": env,
        "manifest": manifest,
        "settings": {
            "execution": "tek makine, sırayla, paralel koşu yok",
            "default_heuristic": DEFAULT_HEURISTIC,
            "default_pp_priority": DEFAULT_PP_PRIORITY,
            "time_limits_s": sorted({s.time_limit_s for s in specs}),
            "time_definitions": {
                "planning_time_s": "planner_result.stats.runtime_s",
                "runner_wall_time_s": "RunResult.wall_time_s: geçerlilik denetimi + planlama + doğrulama",
                "outer_wall_time_s": "dosya okuma + hash + ayrıştırma + runner_wall_time_s",
            },
        },
        "planned_runs": [s.to_dict() for s in specs],
        "completed_runs": [],
        "error": None,
    }
    meta_path = out / METADATA_NAME
    meta_path.write_bytes(_dump(metadata))
    summary = out / SUMMARY_NAME
    with open(summary, "w", encoding="utf-8", newline="") as f:
        f.write(_csv_line({c: c for c in CSV_COLUMNS}))

    try:
        for spec in specs:
            record = run_one(spec, root)
            record["experiment_id"] = metadata["experiment_id"]
            record["metadata_file"] = METADATA_NAME
            with open(out / RUNS_DIR / f"{spec.run_id}.json", "xb") as f:  # var olanı ezmez
                f.write(_dump(record))
            with open(summary, "a", encoding="utf-8", newline="") as f:
                f.write(_csv_line(csv_row(record)))
            metadata["completed_runs"].append(spec.run_id)
            meta_path.write_bytes(_dump(metadata))
            if progress:
                progress(record)
    except BaseException as exc:
        metadata["status"] = "durduruldu"
        metadata["error"] = f"{type(exc).__name__}: {exc}"
        metadata["finished_at_utc"] = _utc_now()
        meta_path.write_bytes(_dump(metadata))
        raise

    metadata["status"] = "tamamlandi"
    metadata["finished_at_utc"] = _utc_now()
    meta_path.write_bytes(_dump(metadata))
    return out


def read_summary(out_dir: str | Path) -> list[dict[str, str]]:
    with open(Path(out_dir) / SUMMARY_NAME, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def verify_output(out_dir: str | Path) -> list[str]:
    """Metadata, CSV ve ham JSON'ların birbirine tutarlılığını denetler. Boş liste = tutarlı."""
    out = Path(out_dir)
    problems: list[str] = []
    meta_path = out / METADATA_NAME
    if not meta_path.is_file():
        return [f"{METADATA_NAME} yok"]
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    planned = {r["run_id"]: r for r in meta.get("planned_runs", [])}
    completed = meta.get("completed_runs", [])
    if not set(completed) <= set(planned):
        problems.append("metadata: planlanmamış tamamlanmış koşu var")
    if meta.get("status") == "tamamlandi" and set(completed) != set(planned):
        problems.append("metadata: tamamlandı ama planlanan koşuların hepsi yok")

    try:
        rows = read_summary(out)
    except FileNotFoundError:
        return problems + [f"{SUMMARY_NAME} yok"]
    csv_ids = [r["run_id"] for r in rows]
    if csv_ids != completed:
        problems.append("summary.csv koşu listesi metadata.completed_runs ile aynı değil")
    raw_ids = {p.stem for p in (out / RUNS_DIR).glob("*.json")}
    if raw_ids != set(completed):
        problems.append(f"ham JSON dosyaları metadata ile uyuşmuyor: fazla {sorted(raw_ids - set(completed))}, "
                        f"eksik {sorted(set(completed) - raw_ids)}")

    hashes: dict[tuple[str, str], set[str]] = {}
    for row in rows:
        rid = row["run_id"]
        raw_path = out / row["raw_json"]
        if not raw_path.is_file():
            continue
        record = json.loads(raw_path.read_text(encoding="utf-8"))
        if record.get("run_id") != rid or record.get("experiment_id") != meta.get("experiment_id"):
            problems.append(f"{rid}: ham kayıt kimliği uyuşmuyor")
        expected_row = {c: _csv_value(v) for c, v in csv_row(record).items()}
        diff = [c for c in CSV_COLUMNS if expected_row[c] != row[c]]
        if diff:
            problems.append(f"{rid}: CSV ile ham JSON farklı: {diff}")
        if rid in planned and record["spec"] != planned[rid]:
            problems.append(f"{rid}: ham kayıttaki koşu girdisi metadata ile farklı")
        res = record["result"]
        if res["status"] != status.COZULDU and (res["soc"] is not None or res["makespan"] is not None):
            problems.append(f"{rid}: çözülmemiş koşuda maliyet yazılmış")
        hashes.setdefault((row["group"], row["scenario_id"]), set()).add(row["scenario_sha256"])
    for key, values in hashes.items():
        if len(values) != 1:
            problems.append(f"{key}: yöntem eşleri farklı senaryo hash'i kullanmış")
    return problems
