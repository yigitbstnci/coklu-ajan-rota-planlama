"""G-027: üç harita ailesinin 54 ana koşusunun çapraz denetimi ve birleşik analizi.

Bu araç yeni koşu üretmez ve kaynak kanıtlara yazmaz. G-024/G-025/G-026'nın kabul edilmiş,
sabit teslim commit'lerindeki ham kayıtları okur:

1. Envanter: her ailenin hash listesindeki her dosya hem diskteki baytlarla hem de sabit
   teslim commit'indeki Git nesnesiyle eşleşmeli; kanıt dizininde listede olmayan dosya olmamalı.
2. Ortak koşullar: üretim commit'i, temiz checkout, manifest hash'i, makine/Python/paket ortamı,
   ayarlar ve süre sınırı üç ailede aynı; ölçüm aralıkları çakışmıyor.
3. Kapsam: 27 senaryo × 2 yöntem = 54 benzersiz koşu, her ailede 18; pilot yok; senaryo
   hash'leri manifestle aynı.
4. Kayıt denetimi: başarılı her rota mevcut temel doğrulayıcıyla yeniden doğrulanır ve maliyet
   kalıcı varıştan yeniden hesaplanır; başarısız durum/boş plan/boş maliyet, known_unsolvable,
   süre ve sayaç sözleşmeleri denetlenir.
5. Birleşik analiz: her satır deney kimliği, koşu kimliği, teslim commit'i ve ham kayıt
   SHA-256'sına bağlı; harita × ajan × yöntem tablosu, eşleşmiş maliyet ve üç SVG grafik.
   Üç metadata tek bir deneymiş gibi birleştirilmez.

Kullanım (depo kökünden):
    python scripts/g027/capraz.py --out docs/hafta-11/g-027          # denetle ve yaz
    python scripts/g027/capraz.py --out docs/hafta-11/g-027 --check  # denetle, bayt bayt karşılaştır
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import statistics
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mapf.core import status  # noqa: E402
from mapf.experiments.execute import verify_output  # noqa: E402
from mapf.experiments.matrix import method_options, run_id, scenario_from_bytes, sha256_bytes  # noqa: E402
from mapf.validate import plan_from_dict, validate  # noqa: E402

# Kabul edilmiş teslimler (D-004). Commit'ler sabittir; kanıt bu sürümlerden okunur.
FAMILIES: tuple[dict[str, str], ...] = (
    {
        "task": "G-024",
        "map_type": "random",
        "label": "Rastgele",
        "evidence": "docs/hafta-11/kanit/g-024-random",
        "hash_list": "docs/hafta-11/g-024/kanit-hashleri.txt",
        "family_results": "docs/hafta-11/g-024/sonuclar.json",
        "delivery_commit": "e464942d12a4b21f0e9dbdeaebe4f9fd77c37139",
        "pr": "77",
    },
    {
        "task": "G-025",
        "map_type": "warehouse",
        "label": "Depo",
        "evidence": "docs/hafta-11/kanit/g-025-warehouse",
        "hash_list": "docs/hafta-11/g-025/kanit-hashleri.txt",
        "family_results": "docs/hafta-11/g-025/sonuclar.json",
        "delivery_commit": "df9c65878ba4359677b5c00db9b767923380b544",
        "pr": "78",
    },
    {
        "task": "G-026",
        "map_type": "bottleneck",
        "label": "Darboğaz",
        "evidence": "docs/hafta-11/kanit/g-026-bottleneck",
        "hash_list": "docs/hafta-11/g-026/kanit-hashleri.txt",
        "family_results": "docs/hafta-11/g-026/sonuclar.json",
        "delivery_commit": "c4e8abbd8b0cec555c3f13d8959c995632e544e4",
        "pr": "79",
    },
)
PRODUCTION_COMMIT = "b5eb4c586efc2745a4117a9495950fcf61d570d3"
MANIFEST_PATH = "scenarios/generated/manifest.json"
MANIFEST_SHA256 = "f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5"
METHODS = ("pp", "cbs")
METHOD_LABEL = {"pp": "PP", "cbs": "CBS"}
AGENT_COUNTS = (2, 4, 8)
SEEDS = (11, 22, 33)
TIME_LIMIT_S = 30.0
TIME_TOLERANCE_S = 0.5
ENV_KEYS = (
    "os",
    "machine",
    "cpu_model",
    "cpu_count",
    "ram_bytes",
    "python_version",
    "python_implementation",
    "packages",
    "mapf_pyproject_version",
    "missing",
)
SETTING_KEYS = ("execution", "default_heuristic", "default_pp_priority", "time_limits_s", "time_definitions")
COUNTERS = ("low_level_expanded", "low_level_generated", "low_level_calls")
NA = "—"

GitReader = Callable[[str, str], bytes | None]


class AuditFailure(Exception):
    pass


def git_blob(commit: str, path: str) -> bytes | None:
    """Sabit commit'teki dosya baytları; yoksa None."""
    try:
        out = subprocess.run(
            ["git", "--no-replace-objects", "show", f"{commit}:{path}"],
            cwd=REPO_ROOT,
            capture_output=True,
            check=True,
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


# ---- 1. envanter ---------------------------------------------------------------


def parse_hash_list(text: str) -> dict[str, str]:
    entries: dict[str, str] = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        if rel in entries:
            raise AuditFailure(f"hash listesinde yinelenen dosya: {rel}")
        entries[rel] = digest
    return entries


def inventory(root: Path, fam: dict[str, str], read_git: GitReader | None) -> tuple[list[str], list[dict]]:
    """Hash listesi ↔ disk ↔ sabit teslim commit'i. (sorunlar, dosya satırları)"""
    problems: list[str] = []
    rows: list[dict] = []
    tag = fam["task"]
    hl_path = root / fam["hash_list"]
    if not hl_path.is_file():
        return [f"{tag}: hash listesi yok: {fam['hash_list']}"], rows
    listed = parse_hash_list(hl_path.read_text(encoding="utf-8"))
    evidence = root / fam["evidence"]
    on_disk = {p.relative_to(evidence).as_posix() for p in evidence.rglob("*") if p.is_file()}
    for extra in sorted(on_disk - set(listed)):
        problems.append(f"{tag}: hash listesinde olmayan kanıt dosyası: {extra}")
    for missing in sorted(set(listed) - on_disk):
        problems.append(f"{tag}: kanıt dosyası eksik: {missing}")
    if read_git is not None:
        hl_git = read_git(fam["delivery_commit"], fam["hash_list"])
        if hl_git is None or hl_git != hl_path.read_bytes():
            problems.append(f"{tag}: hash listesi teslim commit'indeki hâliyle aynı değil")
    for rel, digest in sorted(listed.items()):
        path = evidence / rel
        if not path.is_file():
            continue
        actual = sha256_bytes(path.read_bytes())
        if actual != digest:
            problems.append(f"{tag}: {rel} SHA-256 hash listesiyle uyuşmuyor")
        git_ok = None
        if read_git is not None:
            blob = read_git(fam["delivery_commit"], f"{fam['evidence']}/{rel}")
            # Hem hash listesi hem diskteki baytlar sabit teslim nesnesiyle aynı olmalı.
            git_ok = blob is not None and sha256_bytes(blob) == digest == actual
            if not git_ok:
                problems.append(f"{tag}: {rel} teslim commit'i {fam['delivery_commit'][:7]} ile eşleşmiyor")
        rows.append({"task": tag, "path": f"{fam['evidence']}/{rel}", "sha256": digest, "git_match": git_ok})
    return problems, rows


# ---- 2. ortak koşullar ----------------------------------------------------------


def check_common(metas: dict[str, dict]) -> list[str]:
    problems: list[str] = []
    ref_task = FAMILIES[0]["task"]
    ref = metas[ref_task]
    for fam in FAMILIES:
        tag = fam["task"]
        m = metas[tag]
        env, git = m.get("environment") or {}, (m.get("environment") or {}).get("git") or {}
        if m.get("status") != "tamamlandi":
            problems.append(f"{tag}: metadata durumu {m.get('status')!r}")
        if git.get("commit") != PRODUCTION_COMMIT:
            problems.append(f"{tag}: üretim commit'i {git.get('commit')} (beklenen {PRODUCTION_COMMIT})")
        if git.get("dirty") is not False:
            problems.append(f"{tag}: üretim checkout'u temiz değil veya bilinmiyor")
        if (m.get("manifest") or {}).get("sha256") != MANIFEST_SHA256:
            problems.append(f"{tag}: manifest hash'i farklı")
        for key in ENV_KEYS:
            if env.get(key) != (ref.get("environment") or {}).get(key):
                problems.append(f"{tag}: ortam alanı '{key}' {ref_task} ile farklı (farklı makine/sürüm)")
        for key in SETTING_KEYS:
            if (m.get("settings") or {}).get(key) != (ref.get("settings") or {}).get(key):
                problems.append(f"{tag}: ayar '{key}' {ref_task} ile farklı")
        if (m.get("settings") or {}).get("time_limits_s") != [TIME_LIMIT_S]:
            problems.append(f"{tag}: süre sınırı {m.get('settings', {}).get('time_limits_s')}")
    windows = sorted((metas[f["task"]]["started_at_utc"], metas[f["task"]]["finished_at_utc"], f["task"]) for f in FAMILIES)
    for (s1, e1, t1), (s2, _e2, t2) in zip(windows, windows[1:]):
        if s2 <= e1:
            problems.append(f"ölçüm aralıkları çakışıyor: {t1} ({s1}–{e1}) ve {t2} ({s2})")
    return problems


# ---- 3–4. kapsam ve kayıt denetimi ------------------------------------------------


def expected_run_ids(map_type: str) -> list[str]:
    return [run_id("main", f"{map_type}-a{n:02d}-s{s}", m) for n in AGENT_COUNTS for s in SEEDS for m in METHODS]


def audit_record(record: dict[str, Any], map_type: str, root: Path, manifest_rows: dict[str, dict]) -> list[str]:
    problems: list[str] = []
    rid = record.get("run_id", "?")
    spec, res = record["spec"], record["result"]

    def bad(msg: str) -> None:
        problems.append(f"{rid}: {msg}")

    if spec["group"] != "main" or spec["map_type"] != map_type:
        bad(f"yanlış grup/aile: {spec['group']}/{spec['map_type']}")
    if spec["method"] not in METHODS or spec["options"] != method_options(spec["method"]):
        bad(f"yöntem/seçenek G-005 ile uyuşmuyor: {spec['method']} {spec['options']}")
    if spec["time_limit_s"] != TIME_LIMIT_S:
        bad(f"süre sınırı {spec['time_limit_s']}")
    row = manifest_rows.get(spec["scenario_id"])
    if row is None or row["sha256"] != spec["scenario_sha256"] or row["path"] != spec["scenario_path"]:
        bad("senaryo yolu/hash'i manifestle uyuşmuyor")
    path = root / spec["scenario_path"]
    if not path.is_file():
        bad("senaryo dosyası yok")
        return problems
    data = path.read_bytes()
    if sha256_bytes(data) != spec["scenario_sha256"]:
        bad("senaryo baytları kayıttaki hash ile uyuşmuyor")
        return problems
    scenario = scenario_from_bytes(data)

    st, pst, plan = res["status"], res["planner_status"], res["plan"]
    if st not in status.ALL:
        bad(f"bilinmeyen durum {st}")
    if res["known_unsolvable"] != scenario.known_unsolvable:
        bad("known_unsolvable senaryo etiketinden farklı")
    if st == status.COZULDU:
        if plan is None:
            bad("COZULDU ama plan yok")
        else:
            report = validate(scenario, plan_from_dict(plan))
            if not report.valid:
                bad(f"rota bağımsız doğrulamadan geçmedi: {report.violations[:2]}")
            elif (res["soc"], res["makespan"]) != (report.soc, report.makespan):
                bad(f"maliyet yeniden hesapla uyuşmuyor: kayıt {res['soc']}/{res['makespan']}, "
                    f"hesap {report.soc}/{report.makespan}")
        if pst != status.COZULDU:
            bad(f"COZULDU ama planlayıcı durumu {pst}")
    else:
        if res["soc"] is not None or res["makespan"] is not None:
            bad("başarısız koşuda maliyet yazılmış")
        if st in (status.ZAMAN_ASIMI, status.COZUM_BULUNAMADI):
            if plan is not None:
                bad("plansız durumda plan var")
            if pst != st:
                bad(f"planlayıcı durumu {pst} korunmamış")
        elif st == status.GECERSIZ_CIKTI and (plan is None or validate(scenario, plan_from_dict(plan)).valid):
            bad("GECERSIZ_CIKTI ama geçersiz plan kanıtı yok")
    stats = res.get("stats") or {}
    if st not in (status.GECERSIZ_SENARYO, status.HATA):
        for c in COUNTERS:
            v = stats.get(c)
            if not isinstance(v, int) or isinstance(v, bool) or v < 0:
                bad(f"{c} geçersiz: {v!r}")
        hl = stats.get("high_level_nodes")
        if spec["method"] == "pp" and hl is not None:
            bad(f"PP üst seviye sayacı uygulanamaz (None) olmalı, bulunan {hl!r}")
        if spec["method"] == "cbs" and (not isinstance(hl, int) or isinstance(hl, bool) or hl < 0):
            bad(f"CBS üst seviye sayacı geçersiz: {hl!r}")
    pt, rt, ot = record["planning_time_s"], record["runner_wall_time_s"], record["outer_wall_time_s"]
    if pst is not None:
        if pt != stats.get("runtime_s"):
            bad("planning_time_s, stats.runtime_s ile aynı değil (saniye)")
        if not (isinstance(pt, (int, float)) and 0 <= pt <= rt <= ot):
            bad(f"süre sırası bozuk: {pt}, {rt}, {ot}")
        elif pt > TIME_LIMIT_S + TIME_TOLERANCE_S:
            bad(f"planlama süresi sınırı aşıyor: {pt}")
        if st == status.ZAMAN_ASIMI and pt < TIME_LIMIT_S:
            bad(f"ZAMAN_ASIMI ama planlama süresi sınırın altında: {pt}")
    return problems


def load_family(root: Path, fam: dict[str, str]) -> tuple[dict, list[tuple[dict, bytes]], list[str]]:
    """(metadata, okunabilen kayıtlar, sorunlar). Eksik/bozuk ham kayıt istisna değil bulgudur."""
    evidence = root / fam["evidence"]
    meta = _load_json(evidence / "metadata.json")
    records, problems = [], []
    for rid in meta.get("completed_runs", []):
        path = evidence / "runs" / f"{rid}.json"
        if not path.is_file():
            problems.append(f"{fam['task']}: {rid}: ham kayıt yok")
            continue
        raw = path.read_bytes()
        try:
            record = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            problems.append(f"{fam['task']}: {rid}: ham kayıt okunamadı: {exc}")
            continue
        if record.get("run_id") != rid:
            problems.append(f"{fam['task']}: {rid}: dosyadaki koşu kimliği {record.get('run_id')!r}")
        records.append((record, raw))
    return meta, records, problems


def audit_all(root: Path, read_git: GitReader | None = git_blob) -> tuple[list[str], dict[str, Any]]:
    """Bütün denetimler. (sorunlar, türetilmiş veri)"""
    problems: list[str] = []
    files: list[dict] = []
    metas: dict[str, dict] = {}
    rows: list[dict] = []
    manifest_bytes = (root / MANIFEST_PATH).read_bytes()
    if sha256_bytes(manifest_bytes) != MANIFEST_SHA256:
        problems.append("depodaki manifest hash'i sabitlenen hash'ten farklı")
    manifest_rows = {r["scenario_id"]: r for r in json.loads(manifest_bytes.decode("utf-8"))["scenarios"]}

    all_ids: list[str] = []
    for fam in FAMILIES:
        tag = fam["task"]
        inv_problems, inv_rows = inventory(root, fam, read_git)
        problems += inv_problems
        files += inv_rows
        problems += [f"{tag}: {p}" for p in verify_output(root / fam["evidence"])]
        meta, records, load_problems = load_family(root, fam)
        problems += load_problems
        metas[tag] = meta
        planned = [r["run_id"] for r in meta.get("planned_runs", [])]
        if sorted(planned) != sorted(expected_run_ids(fam["map_type"])):
            problems.append(f"{tag}: planlanan koşular {fam['map_type']} ailesinin 18 koşusu değil")
        if meta.get("completed_runs") != planned:
            problems.append(f"{tag}: tamamlanan koşular planlananla aynı değil")
        for record, raw in records:
            all_ids.append(record["run_id"])
            problems += [f"{tag}: {p}" for p in audit_record(record, fam["map_type"], root, manifest_rows)]
            rows.append(flatten(fam, meta, record, raw))
    problems += check_common(metas)
    dupes = sorted({r for r in all_ids if all_ids.count(r) > 1})
    if dupes:
        problems.append(f"yinelenen koşu kimlikleri: {dupes}")
    if len(set(all_ids)) != 54:
        problems.append(f"benzersiz koşu sayısı {len(set(all_ids))}, beklenen 54")
    scenarios = {r["scenario_id"] for r in rows}
    if scenarios != set(manifest_rows):
        problems.append("27 manifest senaryosunun hepsi ve yalnızca onlar kapsanmıyor")
    if any(r["scenario_id"].startswith("S-") for r in rows):
        problems.append("pilot kaydı ana kümede")
    pairs: dict[str, set] = {}
    for r in rows:
        pairs.setdefault(r["scenario_id"], set()).add(r["scenario_sha256"])
    for sid, hashes in pairs.items():
        if len(hashes) != 1:
            problems.append(f"{sid}: yöntem eşleri farklı senaryo hash'i kullanmış")
    return problems, {"files": files, "rows": rows, "metas": metas}


# ---- 5. birleşik analiz -----------------------------------------------------------


def flatten(fam: dict[str, str], meta: dict, record: dict, raw: bytes) -> dict[str, Any]:
    spec, res = record["spec"], record["result"]
    stats = res.get("stats") or {}
    return {
        "task": fam["task"],
        "experiment_id": meta["experiment_id"],
        "delivery_commit": fam["delivery_commit"],
        "run_id": record["run_id"],
        "raw_json": f"{fam['evidence']}/runs/{record['run_id']}.json",
        "raw_sha256": sha256_bytes(raw),
        "map_type": spec["map_type"],
        "scenario_id": spec["scenario_id"],
        "scenario_sha256": spec["scenario_sha256"],
        "agent_count": spec["agent_count"],
        "seed": spec["seed"],
        "method": spec["method"],
        "status": res["status"],
        "known_unsolvable": res["known_unsolvable"],
        "planning_time_s": record["planning_time_s"],
        "runner_wall_time_s": record["runner_wall_time_s"],
        "outer_wall_time_s": record["outer_wall_time_s"],
        "soc": res["soc"],
        "makespan": res["makespan"],
        "low_level_calls": stats.get("low_level_calls"),
        "low_level_expanded": stats.get("low_level_expanded"),
        "low_level_generated": stats.get("low_level_generated"),
        "high_level_nodes": stats.get("high_level_nodes"),
        "high_level_generated": stats.get("high_level_generated"),
    }


def _median(values: list) -> float | None:
    return statistics.median(values) if values else None


def _mean(values: list) -> float | None:
    return statistics.fmean(values) if values else None


def group_table(rows: list[dict]) -> list[dict]:
    out = []
    for fam in FAMILIES:
        for n in AGENT_COUNTS:
            for m in METHODS:
                g = [r for r in rows if r["map_type"] == fam["map_type"] and r["agent_count"] == n and r["method"] == m]
                counts = {s: sum(r["status"] == s for r in g) for s in status.ALL}
                denominator = sum(v for s, v in counts.items() if s != status.GECERSIZ_SENARYO)
                solved = [r for r in g if r["status"] == status.COZULDU]
                ran = [r for r in g if r["low_level_expanded"] is not None]
                out.append(
                    {
                        "map_type": fam["map_type"],
                        "agent_count": n,
                        "method": m,
                        "runs": len(g),
                        "statuses": {s: v for s, v in counts.items() if v},
                        "solved": len(solved),
                        "denominator": denominator,
                        "success_rate": len(solved) / denominator if denominator else None,
                        "invalid_input": counts[status.GECERSIZ_SENARYO],
                        "timeouts": counts[status.ZAMAN_ASIMI],
                        "median_planning_time_s_solved": _median([r["planning_time_s"] for r in solved]),
                        "n_time": len(solved),
                        "median_soc_solved": _median([r["soc"] for r in solved]),
                        "median_makespan_solved": _median([r["makespan"] for r in solved]),
                        "n_counter": len(ran),
                        "median_low_level_expanded": _median([r["low_level_expanded"] for r in ran]),
                        "mean_low_level_expanded": _mean([r["low_level_expanded"] for r in ran]),
                        "median_high_level_nodes": (
                            None if m == "pp" else _median([r["high_level_nodes"] for r in ran])
                        ),
                        "max_high_level_nodes": None if m == "pp" else (max(r["high_level_nodes"] for r in ran) if ran else None),
                    }
                )
    return out


def matched_costs(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """Senaryo düzeyi eşleşmeler ve harita × ajan özetleri (fark = PP − CBS)."""
    by_sid: dict[str, dict[str, dict]] = {}
    for r in rows:
        by_sid.setdefault(r["scenario_id"], {})[r["method"]] = r
    pairs = []
    for sid in sorted(by_sid, key=lambda s: ([f["map_type"] for f in FAMILIES].index(by_sid[s]["pp"]["map_type"]),
                                              by_sid[s]["pp"]["agent_count"], by_sid[s]["pp"]["seed"])):
        p, c = by_sid[sid]["pp"], by_sid[sid]["cbs"]
        both = p["status"] == status.COZULDU and c["status"] == status.COZULDU
        pairs.append(
            {
                "scenario_id": sid,
                "map_type": p["map_type"],
                "agent_count": p["agent_count"],
                "seed": p["seed"],
                "matched": both,
                "soc_pp": p["soc"],
                "soc_cbs": c["soc"],
                "soc_diff": p["soc"] - c["soc"] if both else None,
                "makespan_diff": p["makespan"] - c["makespan"] if both else None,
            }
        )
    summary = []
    for fam in FAMILIES:
        for n in AGENT_COUNTS:
            g = [x for x in pairs if x["map_type"] == fam["map_type"] and x["agent_count"] == n]
            mt = [x for x in g if x["matched"]]
            summary.append(
                {
                    "map_type": fam["map_type"],
                    "agent_count": n,
                    "scenarios": len(g),
                    "matched": len(mt),
                    "soc_diffs": [x["soc_diff"] for x in mt],
                    "mean_soc_diff": _mean([x["soc_diff"] for x in mt]),
                    "sum_soc_diff": sum(x["soc_diff"] for x in mt) if mt else None,
                    "mean_makespan_diff": _mean([x["makespan_diff"] for x in mt]),
                    "cbs_better": sum(x["soc_diff"] > 0 for x in mt),
                    "equal": sum(x["soc_diff"] == 0 for x in mt),
                    "pp_better": sum(x["soc_diff"] < 0 for x in mt),
                }
            )
    return pairs, summary


def failures(rows: list[dict]) -> list[dict]:
    out = []
    by_sid = {(r["scenario_id"], r["method"]): r for r in rows}
    for r in rows:
        if r["status"] == status.COZULDU:
            continue
        other = by_sid[(r["scenario_id"], "pp" if r["method"] == "cbs" else "cbs")]
        if r["status"] == status.ZAMAN_ASIMI:
            cls = "Süre sınırı: planlayıcı 30 s içinde sonuç döndürmedi; kod/altyapı kusuru gösteren bulgu yok"
        elif r["status"] == status.COZUM_BULUNAMADI:
            cls = "Algoritma sonuç bulamadı (çözümsüzlük kanıtı değil)"
        elif r["status"] in (status.GECERSIZ_CIKTI, status.HATA):
            cls = "Kod/altyapı kusuru adayı: incelenmeli"
        else:
            cls = "Geçersiz girdi: teknik kusur"
        out.append(
            {
                "run_id": r["run_id"],
                "task": r["task"],
                "status": r["status"],
                "class": cls,
                "planning_time_s": r["planning_time_s"],
                "high_level_nodes": r["high_level_nodes"],
                "low_level_expanded": r["low_level_expanded"],
                "other_method_status": other["status"],
                "other_method_soc": other["soc"],
                "solvable_evidence": other["status"] == status.COZULDU,
                "known_unsolvable": r["known_unsolvable"],
            }
        )
    return out


def cross_check_family_results(root: Path, table: list[dict]) -> list[str]:
    """Aile araçlarının kendi analizleriyle (ayrı kod yolu) her hücreyi karşılaştırır."""
    problems = []
    keys = (
        ("solved", "solved"),
        ("denominator", "denominator"),
        ("timeouts", "timeouts"),
        ("median_planning_time_s_solved", "median_planning_time_s_solved"),
        ("median_soc_solved", "median_soc_solved"),
        ("median_low_level_expanded", "median_low_level_expanded"),
        ("median_high_level_nodes", "median_high_level_nodes"),
    )
    for fam in FAMILIES:
        fr = _load_json(root / fam["family_results"])
        for g in fr["groups"]:
            mine = next(t for t in table if t["map_type"] == fam["map_type"]
                        and t["agent_count"] == g["agent_count"] and t["method"] == g["method"])
            for a, b in keys:
                if mine[a] != g[b]:
                    problems.append(f"{fam['task']} {g['agent_count']} {g['method']}: {a} {mine[a]} ≠ aile analizi {g[b]}")
    return problems


# ---- yazım -------------------------------------------------------------------------


def _fmt(v: Any, digits: int = 4) -> str:
    if v is None:
        return NA
    if isinstance(v, bool):
        return "evet" if v else "hayır"
    if isinstance(v, float):
        if v.is_integer():
            return str(int(v))
        if abs(v) < 10 ** -digits:
            return f"{v:.2e}"
        return f"{v:.{digits}f}".rstrip("0").rstrip(".")
    return str(v)


def _label(map_type: str) -> str:
    return next(f["label"] for f in FAMILIES if f["map_type"] == map_type)


def to_markdown(table, pair_summary, pairs, fails, inv_files, metas) -> str:
    out = [
        "<!-- scripts/g027/capraz.py tarafından kabul edilmiş ham kayıtlardan üretildi; elle düzenlemeyin. -->",
        "",
        "## Kaynak kümeler",
        "",
        "| Görev | Deney kimliği | Teslim commit'i | Ölçüm (UTC) | Koşu | Kanıt dosyası |",
        "| --- | --- | --- | --- | ---: | ---: |",
    ]
    for fam in FAMILIES:
        m = metas[fam["task"]]
        nfiles = sum(1 for f in inv_files if f["task"] == fam["task"])
        out.append(
            f"| {fam['task']} (PR #{fam['pr']}) | `{m['experiment_id']}` | `{fam['delivery_commit'][:7]}` | "
            f"{m['started_at_utc']} – {m['finished_at_utc']} | {len(m['completed_runs'])} | {nfiles} |"
        )
    out += [
        "",
        "## Harita × ajan × yöntem",
        "",
        "Başarı = COZULDU / geçerli girdili koşu (ZAMAN_ASIMI ve diğer başarısızlıklar paydada). "
        "Süre: yalnızca başarılı koşuların planlama süresi medyanı (s), n = başarılı örnek; zaman aşımı dahil değil. "
        "SoC/makespan: yalnızca başarılı koşuların medyanı. A* genişletme ve CBS üst düğüm: planlayıcının çalıştığı "
        "bütün koşular (zaman aşımı dahil), n_sayaç ile. PP üst seviye sayacı uygulanamaz.",
        "",
        "| Harita | Ajan | Yöntem | Durumlar | Başarı | Oran | ZA | Medyan planlama (s) [n] | Medyan SoC | "
        "Medyan makespan | A* genişletme medyan / ortalama [n_sayaç] | CBS üst düğüm medyan / en büyük |",
        "| --- | ---: | --- | --- | ---: | ---: | ---: | --- | ---: | ---: | --- | --- |",
    ]
    for t in table:
        st = ", ".join(f"{k} {v}" for k, v in t["statuses"].items())
        hl = "uygulanamaz" if t["method"] == "pp" else f"{_fmt(t['median_high_level_nodes'])} / {_fmt(t['max_high_level_nodes'])}"
        out.append(
            f"| {_label(t['map_type'])} | {t['agent_count']} | {METHOD_LABEL[t['method']]} | {st} | "
            f"{t['solved']}/{t['denominator']} | {_fmt(t['success_rate'], 2)} | {t['timeouts']} | "
            f"{_fmt(t['median_planning_time_s_solved'])} [{t['n_time']}] | {_fmt(t['median_soc_solved'])} | "
            f"{_fmt(t['median_makespan_solved'])} | {_fmt(t['median_low_level_expanded'])} / "
            f"{_fmt(t['mean_low_level_expanded'], 1)} [{t['n_counter']}] | {hl} |"
        )
    out += [
        "",
        "## Eşleşmiş maliyet (PP − CBS)",
        "",
        "Yalnızca iki yöntemin de doğrulanmış çözdüğü senaryolar. Pozitif = PP daha pahalı. Eşleşme yoksa karşılaştırılamadı.",
        "",
        "| Harita | Ajan | Eşleşen / senaryo | SoC farkları | Ortalama SoC farkı | Ortalama makespan farkı | CBS ucuz / eşit / PP ucuz |",
        "| --- | ---: | ---: | --- | ---: | ---: | --- |",
    ]
    for s in pair_summary:
        diffs = ", ".join(str(d) for d in s["soc_diffs"]) if s["matched"] else "karşılaştırılamadı"
        out.append(
            f"| {_label(s['map_type'])} | {s['agent_count']} | {s['matched']}/{s['scenarios']} | {diffs} | "
            f"{_fmt(s['mean_soc_diff'], 2)} | {_fmt(s['mean_makespan_diff'], 2)} | "
            f"{s['cbs_better']} / {s['equal']} / {s['pp_better']} |"
        )
    unmatched = [p for p in pairs if not p["matched"]]
    if unmatched:
        out += ["", "Eşleşmeyen senaryolar: " + ", ".join(f"`{p['scenario_id']}`" for p in unmatched) + "."]
    out += [
        "",
        "## Başarısızlık sınıflaması",
        "",
        "| Koşu | Görev | Durum | Sınıf | Planlama (s) | CBS üst düğüm | A* genişletme | Diğer yöntem | Çözülebilirlik kanıtı |",
        "| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |",
    ]
    if not fails:
        out.append("| — | — | — | Başarısız koşu yok | — | — | — | — | — |")
    for f in fails:
        ev = f"evet: diğer yöntem doğrulanmış SoC {f['other_method_soc']}" if f["solvable_evidence"] else "yok"
        out.append(
            f"| `{f['run_id']}` | {f['task']} | {f['status']} | {f['class']} | {_fmt(f['planning_time_s'], 5)} | "
            f"{_fmt(f['high_level_nodes'])} | {_fmt(f['low_level_expanded'])} | {f['other_method_status']} | {ev} |"
        )
    return "\n".join(out) + "\n"


def rows_csv(rows: list[dict]) -> bytes:
    buf = io.StringIO()
    cols = list(rows[0])
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(cols)
    for r in rows:
        w.writerow(["" if r[c] is None else ("true" if r[c] is True else "false" if r[c] is False else r[c]) for c in cols])
    return buf.getvalue().encode("utf-8")


# ---- svg ---------------------------------------------------------------------------

W, H = 760, 400
LEFT, RIGHT, TOP, BOTTOM = 70, 20, 56, 92
COLORS = {"pp": "#2a6fdb", "cbs": "#d9822b"}


def _svg(title: str, body: list[str], note: str, data: Any) -> str:
    desc = json.dumps(data, ensure_ascii=False).replace("--", "- -")
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            'font-family="DejaVu Sans, Arial, sans-serif" font-size="12">',
            f"<desc>{desc}</desc>",
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
            f'<text x="{W / 2}" y="22" text-anchor="middle" font-size="15" font-weight="bold">{title}</text>',
            *body,
            f'<text x="{W / 2}" y="{H - 8}" text-anchor="middle" font-size="11" fill="#444">{note}</text>',
            "</svg>",
        ]
    ) + "\n"


def _axes(y_label: str, ticks: list[tuple[float, str]]) -> list[str]:
    base = H - BOTTOM
    body = [
        f'<line x1="{LEFT}" y1="{TOP}" x2="{LEFT}" y2="{base}" stroke="#333"/>',
        f'<line x1="{LEFT}" y1="{base}" x2="{W - RIGHT}" y2="{base}" stroke="#333"/>',
        f'<text x="16" y="{(TOP + base) / 2}" transform="rotate(-90 16 {(TOP + base) / 2})" text-anchor="middle">{y_label}</text>',
    ]
    for y, lab in ticks:
        body.append(f'<line x1="{LEFT - 4}" y1="{y:.2f}" x2="{W - RIGHT}" y2="{y:.2f}" stroke="#e2e2e2"/>')
        body.append(f'<text x="{LEFT - 8}" y="{y + 4:.2f}" text-anchor="end" font-size="10">{lab}</text>')
    return body


def _legend() -> list[str]:
    x = W - RIGHT - 140
    out = []
    for i, m in enumerate(METHODS):
        out.append(f'<rect x="{x + i * 70}" y="{TOP - 22}" width="12" height="12" fill="{COLORS[m]}"/>')
        out.append(f'<text x="{x + i * 70 + 16}" y="{TOP - 12}">{METHOD_LABEL[m]}</text>')
    return out


def _slots() -> list[tuple[str, int, float]]:
    plot_w = W - LEFT - RIGHT
    n = len(FAMILIES) * len(AGENT_COUNTS)
    return [
        (f["map_type"], a, LEFT + plot_w * (i * len(AGENT_COUNTS) + j + 0.5) / n)
        for i, f in enumerate(FAMILIES)
        for j, a in enumerate(AGENT_COUNTS)
    ]


def _x_labels(body: list[str]) -> None:
    base = H - BOTTOM
    plot_w = W - LEFT - RIGHT
    for mt, a, cx in _slots():
        body.append(f'<text x="{cx:.1f}" y="{base + 16}" text-anchor="middle" font-size="11">{a} ajan</text>')
    for i, f in enumerate(FAMILIES):
        cx = LEFT + plot_w * (i + 0.5) / len(FAMILIES)
        body.append(f'<text x="{cx:.1f}" y="{base + 62}" text-anchor="middle" font-weight="bold">{f["label"]}</text>')
        if i:
            x = LEFT + plot_w * i / len(FAMILIES)
            body.append(f'<line x1="{x:.1f}" y1="{TOP}" x2="{x:.1f}" y2="{base + 66}" stroke="#bbb" stroke-dasharray="3 3"/>')


def _bars(table, value, y_of, sub, missing) -> tuple[list[str], list]:
    base = H - BOTTOM
    bar_w = 24
    body, data = [], []
    for mt, a, cx in _slots():
        for k, m in enumerate(METHODS):
            t = next(t for t in table if t["map_type"] == mt and t["agent_count"] == a and t["method"] == m)
            v = value(t)
            x = cx + (k - 1) * (bar_w + 3) + 1.5
            data.append({"map_type": mt, "agent_count": a, "method": m, "value": v})
            if v is None:
                body.append(f'<text x="{x + bar_w / 2:.1f}" y="{base - 6}" text-anchor="middle" font-size="9" '
                            f'fill="{COLORS[m]}" transform="rotate(-90 {x + bar_w / 2:.1f} {base - 6})">{missing}</text>')
            else:
                y = y_of(v)
                body.append(f'<rect x="{x:.1f}" y="{y:.2f}" width="{bar_w}" height="{base - y:.2f}" fill="{COLORS[m]}"/>')
            body.append(f'<text x="{x + bar_w / 2:.1f}" y="{base + 30 + 10 * k}" text-anchor="middle" font-size="8" '
                        f'fill="{COLORS[m]}">{sub(t)}</text>')
    return body, data


def success_svg(table) -> str:
    base, top = H - BOTTOM, TOP + 6
    y_of = lambda v: base - v * (base - top)  # noqa: E731
    body = _axes("Başarı oranı (COZULDU / geçerli girdi)", [(y_of(q / 4), f"{q * 25}%") for q in range(5)])
    bars, data = _bars(table, lambda t: t["success_rate"], y_of, lambda t: f"{t['solved']}/{t['denominator']} ZA{t['timeouts']}", "veri yok")
    body += bars + _legend()
    _x_labels(body)
    return _svg("Üç harita ailesi: başarı oranı", body,
                "Her çubuk 3 senaryo (tohum 11/22/33). Alt etiket: başarı/payda, ZA = zaman aşımı (paydada). Sınır 30 s.", data)


def time_svg(table) -> str:
    vals = [t["median_planning_time_s_solved"] for t in table if t["median_planning_time_s_solved"]]
    base, top = H - BOTTOM, TOP + 6
    lo, hi = (math.floor(math.log10(min(vals))), math.ceil(math.log10(max(vals)))) if vals else (-4, 0)
    hi = hi if hi > lo else lo + 1
    y_of = lambda v: base - (math.log10(v) - lo) / (hi - lo) * (base - top)  # noqa: E731
    body = _axes("Medyan planlama süresi (s, log)", [(y_of(10.0 ** e), f"1e{e}") for e in range(lo, hi + 1)])
    bars, data = _bars(table, lambda t: t["median_planning_time_s_solved"], y_of,
                       lambda t: f"n={t['n_time']} ZA{t['timeouts']}", "başarı yok")
    body += bars + _legend()
    _x_labels(body)
    return _svg("Üç harita ailesi: başarılı koşuların planlama süresi medyanı", body,
                "Yalnızca planlayıcı süresi (stats.runtime_s), yalnızca başarılı koşular; zaman aşımı medyana girmez. Tek makine, tek ölçüm.", data)


def soc_svg(pair_summary) -> str:
    base, top = H - BOTTOM, TOP + 6
    vals = [s["mean_soc_diff"] for s in pair_summary if s["mean_soc_diff"] is not None]
    hi, lo = (max(max(vals), 1.0), min(min(vals), 0.0)) if vals else (1.0, 0.0)
    y_of = lambda v: base - (v - lo) / (hi - lo) * (base - top)  # noqa: E731
    step = max(1, math.ceil((hi - lo) / 5))
    body = _axes("Ortalama SoC_PP − SoC_CBS (adım)", [(y_of(v), str(v)) for v in range(int(lo), int(math.ceil(hi)) + 1, step)])
    zero = y_of(0.0)
    body.append(f'<line x1="{LEFT}" y1="{zero:.2f}" x2="{W - RIGHT}" y2="{zero:.2f}" stroke="#333"/>')
    data = []
    for mt, a, cx in _slots():
        s = next(s for s in pair_summary if s["map_type"] == mt and s["agent_count"] == a)
        v = s["mean_soc_diff"]
        data.append({"map_type": mt, "agent_count": a, "matched": s["matched"], "mean_soc_diff": v, "soc_diffs": s["soc_diffs"]})
        if v is None:
            body.append(f'<text x="{cx:.1f}" y="{zero - 6:.1f}" text-anchor="middle" font-size="9">ortak çözüm yok</text>')
        elif v == 0:
            body.append(f'<circle cx="{cx:.1f}" cy="{zero:.2f}" r="4" fill="#555"/>')
        else:
            y = y_of(v)
            y0, h = (y, zero - y) if v > 0 else (zero, y - zero)
            body.append(f'<rect x="{cx - 14:.1f}" y="{y0:.2f}" width="28" height="{h:.2f}" fill="#7a5cc4"/>')
        if v is not None:
            body.append(f'<text x="{cx:.1f}" y="{min(y_of(v), zero) - 4:.2f}" text-anchor="middle" font-size="10">{_fmt(v, 2)}</text>')
        body.append(f'<text x="{cx:.1f}" y="{base + 30}" text-anchor="middle" font-size="9">eşleşen {s["matched"]}/{s["scenarios"]}</text>')
    _x_labels(body)
    return _svg("Üç harita ailesi: ortak çözümlerde ortalama SoC farkı (PP − CBS)", body,
                "Yalnızca iki yöntemin de doğrulanmış çözdüğü senaryolar; eşleşmeyenler dışarıda. Pozitif = PP daha pahalı.", data)


def build(root: Path, read_git: GitReader | None = git_blob) -> tuple[list[str], dict[str, bytes]]:
    problems, derived = audit_all(root, read_git)
    if problems:
        return problems, {}
    rows = derived["rows"]
    table = group_table(rows)
    pairs, pair_summary = matched_costs(rows)
    fails = failures(rows)
    problems += cross_check_family_results(root, table)
    inv = derived["files"]
    envanter = {
        "production_commit": PRODUCTION_COMMIT,
        "manifest": {"path": MANIFEST_PATH, "sha256": MANIFEST_SHA256},
        "families": [
            {
                **fam,
                "experiment_id": derived["metas"][fam["task"]]["experiment_id"],
                "measurement_utc": [derived["metas"][fam["task"]]["started_at_utc"], derived["metas"][fam["task"]]["finished_at_utc"]],
                "metadata_command": derived["metas"][fam["task"]]["command"],
            }
            for fam in FAMILIES
        ],
        "files": inv,
        "note": "Kaynak kümeler ayrı deneylerdir; bu dosya birleşik metadata değil, envanterdir.",
    }
    files = {
        "envanter.json": (json.dumps(envanter, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        "satirlar.csv": rows_csv(rows),
        "sonuclar.json": (json.dumps({"groups": table, "pairs": pairs, "pair_summary": pair_summary, "failures": fails},
                                     ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        "sonuclar.md": to_markdown(table, pair_summary, pairs, fails, inv, derived["metas"]).encode("utf-8"),
        "basari.svg": success_svg(table).encode("utf-8"),
        "sure.svg": time_svg(table).encode("utf-8"),
        "soc-farki.svg": soc_svg(pair_summary).encode("utf-8"),
    }
    return problems, files


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", required=True)
    p.add_argument("--check", action="store_true", help="yazmadan, diskteki çıktılarla bayt bayt karşılaştır")
    args = p.parse_args(argv)
    problems, files = build(REPO_ROOT)
    if problems:
        print(f"G-027 çapraz denetimi başarısız: {len(problems)} sorun")
        for msg in problems:
            print(f"  {msg}")
        return 1
    res = json.loads(files["sonuclar.json"])
    solved = sum(g["solved"] for g in res["groups"])
    nfiles = len(json.loads(files["envanter.json"])["files"])
    print(f"G-027 çapraz denetimi geçti: 3 aile, 54/54 koşu, {solved} başarılı rota yeniden doğrulandı, "
          f"{nfiles}/{nfiles} kanıt dosyası teslim commit'leriyle eşleşti, aile analizleriyle hücre hücre tutarlı")
    out = Path(args.out)
    if args.check:
        diff = [n for n, d in files.items() if not (out / n).is_file() or (out / n).read_bytes() != d]
        if diff:
            print(f"Farklı/eksik türetilmiş çıktı: {diff}")
            return 1
        print("Türetilmiş çıktılar ham kayıtlardan yeniden üretimle bayt bayt aynı")
        return 0
    out.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (out / name).write_bytes(data)
    print(f"Yazıldı: {', '.join(files)} → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
