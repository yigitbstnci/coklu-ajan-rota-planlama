"""G-026: darboğaz ailesi ana koşu kanıtını planlayıcı çağırmadan bağımsız denetler.

Pilot denetleyicisi (``scripts/audit_pilot.py``) altı pilot örneğine özeldir; bu araç yalnızca
``main`` grubunun ``bottleneck`` ailesindeki 18 koşu içindir. Mevcut temel doğrulayıcı
(``mapf.validate.validate``) ve senaryo modeli kullanılır.

Kontroller:
1. Ortak ``verify_output``: metadata / summary.csv / ham JSON tutarlılığı.
2. Metadata: ``tamamlandi``, 18 planlanan = 18 tamamlanan, üretim commit'i ve kirli olmayan alan,
   manifest hash'i, ortam alanları.
3. Matris: 3 ajan sayısı × 3 tohum × 2 yöntem; yöntem eşleri aynı yol/hash/ayar; G-005 ayarları.
4. Girdi: senaryo dosyasının baytları kayıttaki SHA-256 ile eşleşir.
5. Ham sonuç: COZULDU planları yeniden doğrulanır, SoC/makespan kalıcı varıştan yeniden hesaplanır;
   başarısız koşuda plan/maliyet yok; durum–planlayıcı durumu ve ``known_unsolvable`` ayrımı;
   sayaçlar (PP üst seviye ``None``); süre tanımları ve sınırı.

Kullanım:
    python scripts/g026/denetle.py docs/hafta-11/kanit/g-026-bottleneck \\
        --production-commit b5eb4c586efc2745a4117a9495950fcf61d570d3 \\
        --manifest-sha256 f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5
    python scripts/g026/denetle.py DIZIN ... --hash-list docs/hafta-11/g-026/kanit-hashleri.txt
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mapf.core import status  # noqa: E402
from mapf.experiments.execute import METADATA_NAME, RUNS_DIR, SUMMARY_NAME, verify_output  # noqa: E402
from mapf.experiments.matrix import method_options, run_id, scenario_from_bytes, sha256_bytes  # noqa: E402
from mapf.validate import plan_from_dict, validate  # noqa: E402

MAP_TYPE = "bottleneck"
METHODS = ("pp", "cbs")
AGENT_COUNTS = (2, 4, 8)
SEEDS = (11, 22, 33)
TIME_LIMIT_S = 30.0
# Planlayıcı süre denetimini adım adım yapar; sınırın hemen ötesinde dönmesi beklenir.
TIME_TOLERANCE_S = 0.5
COUNTERS = ("low_level_expanded", "low_level_generated", "low_level_calls")
EXPECTED_RUN_IDS = tuple(
    run_id("main", f"{MAP_TYPE}-a{n:02d}-s{s}", m) for n in AGENT_COUNTS for s in SEEDS for m in METHODS
)


def _load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def audit_record(record: dict[str, Any], scenario_root: Path) -> list[str]:
    """Tek ham kaydı denetler; sorun listesi döndürür."""
    problems: list[str] = []
    rid = record.get("run_id", "?")
    spec, res = record["spec"], record["result"]

    def bad(msg: str) -> None:
        problems.append(f"{rid}: {msg}")

    # Girdi ve ayarlar
    if spec["group"] != "main" or spec["map_type"] != MAP_TYPE:
        bad(f"grup/aile beklenmiyor: {spec['group']}/{spec['map_type']}")
    if spec["method"] not in METHODS:
        bad(f"yöntem {spec['method']!r}")
    elif spec["options"] != method_options(spec["method"]):
        bad(f"seçenekler G-005 ile farklı: {spec['options']}")
    if spec["time_limit_s"] != TIME_LIMIT_S:
        bad(f"süre sınırı {spec['time_limit_s']}")
    scen_path = scenario_root / spec["scenario_path"]
    if not scen_path.is_file():
        bad(f"senaryo dosyası yok: {spec['scenario_path']}")
        return problems
    data = scen_path.read_bytes()
    if sha256_bytes(data) != spec["scenario_sha256"]:
        bad("senaryo baytları kayıttaki SHA-256 ile eşleşmiyor")
        return problems
    scenario = scenario_from_bytes(data)
    if scenario.id != spec["scenario_id"] or len(scenario.agents) != spec["agent_count"]:
        bad("senaryo kimliği/ajan sayısı kayıtla uyuşmuyor")

    # Durum ve etiket
    st, pst = res["status"], res["planner_status"]
    if st not in status.ALL:
        bad(f"bilinmeyen durum {st}")
    if res["known_unsolvable"] != scenario.known_unsolvable:
        bad("known_unsolvable senaryo etiketinden farklı")
    if res["scenario"] != spec["scenario_id"] or res["planner"] != spec["method"]:
        bad("sonuçtaki senaryo/yöntem girdiden farklı")

    plan = res["plan"]
    if st == status.COZULDU:
        if plan is None:
            bad("COZULDU ama plan yok")
        else:
            report = validate(scenario, plan_from_dict(plan))
            if not report.valid:
                bad(f"plan bağımsız doğrulamadan geçmedi: {report.violations[:3]}")
            if (res["soc"], res["makespan"]) != (report.soc, report.makespan):
                bad(f"maliyet yeniden hesapla uyuşmuyor: kayıt {res['soc']}/{res['makespan']}, "
                    f"hesap {report.soc}/{report.makespan}")
            stored = res.get("validation") or {}
            if stored.get("costs") is not None and [int(c) for c in stored["costs"]] != list(report.costs):
                bad("ajan maliyetleri yeniden hesapla uyuşmuyor")
            if not stored.get("valid"):
                bad("kayıtlı doğrulama raporu geçerli değil")
        if pst != status.COZULDU:
            bad(f"COZULDU ama planlayıcı durumu {pst}")
    else:
        if res["soc"] is not None or res["makespan"] is not None:
            bad("başarısız koşuda maliyet yazılmış")
        if st in (status.ZAMAN_ASIMI, status.COZUM_BULUNAMADI):
            if plan is not None:
                bad("plansız durumda plan var")
            if pst != st:
                bad(f"planlayıcı durumu {pst} korunmamış ({st})")
        elif st == status.GECERSIZ_CIKTI:
            if plan is None or validate(scenario, plan_from_dict(plan)).valid:
                bad("GECERSIZ_CIKTI ama geçersiz plan kanıtı yok")
        elif st == status.GECERSIZ_SENARYO:
            bad("hazır manifestte geçersiz girdi: teknik kusur")

    # Sayaçlar
    stats = res.get("stats") or {}
    if st != status.GECERSIZ_SENARYO and st != status.HATA:
        for c in COUNTERS:
            v = stats.get(c)
            if not isinstance(v, int) or isinstance(v, bool) or v < 0:
                bad(f"{c} geçersiz: {v!r}")
        hl = stats.get("high_level_nodes")
        if spec["method"] == "pp" and hl is not None:
            bad(f"PP üst seviye sayacı uygulanamaz olmalı (None), bulunan {hl!r}")
        if spec["method"] == "cbs" and (not isinstance(hl, int) or hl < 0):
            bad(f"CBS üst seviye sayacı geçersiz: {hl!r}")

    # Süreler
    plan_t, runner_t, outer_t = record["planning_time_s"], record["runner_wall_time_s"], record["outer_wall_time_s"]
    if res.get("planner_status") is not None:
        if plan_t != stats.get("runtime_s"):
            bad("planning_time_s stats.runtime_s'ten farklı")
        if not (isinstance(plan_t, (int, float)) and 0 <= plan_t <= runner_t <= outer_t):
            bad(f"süre sırası bozuk: plan {plan_t}, runner {runner_t}, dış {outer_t}")
        elif plan_t > spec["time_limit_s"] + TIME_TOLERANCE_S:
            bad(f"planlama süresi sınırı aşıyor: {plan_t}")
    return problems


def audit(
    evidence: Path,
    scenario_root: Path,
    production_commit: str | None = None,
    manifest_sha256: str | None = None,
) -> list[str]:
    problems = list(verify_output(evidence))
    meta_path = evidence / METADATA_NAME
    if not meta_path.is_file():
        return problems or [f"{METADATA_NAME} yok"]
    meta = _load(meta_path)
    if meta.get("status") != "tamamlandi":
        problems.append(f"metadata durumu {meta.get('status')!r}")
    planned = [r["run_id"] for r in meta.get("planned_runs", [])]
    if sorted(planned) != sorted(EXPECTED_RUN_IDS):
        problems.append("planlanan koşular darboğaz ailesinin 18 koşusu değil")
    if meta.get("completed_runs") != planned:
        problems.append("tamamlanan koşular planlananla aynı değil")
    git = (meta.get("environment") or {}).get("git") or {}
    if production_commit and git.get("commit") != production_commit:
        problems.append(f"üretim commit'i {git.get('commit')}, beklenen {production_commit}")
    if git.get("dirty") is not False:
        problems.append(f"üretim çalışma alanı temiz değil veya bilinmiyor: {git.get('dirty')!r}")
    manifest = meta.get("manifest") or {}
    if manifest_sha256 and manifest.get("sha256") != manifest_sha256:
        problems.append(f"manifest hash'i {manifest.get('sha256')}, beklenen {manifest_sha256}")

    pairs: dict[str, set] = {}
    for rid in planned:
        path = evidence / RUNS_DIR / f"{rid}.json"
        if not path.is_file():
            problems.append(f"{rid}: ham kayıt yok")
            continue
        record = _load(path)
        problems.extend(audit_record(record, scenario_root))
        s = record["spec"]
        pairs.setdefault(s["scenario_id"], set()).add((s["scenario_path"], s["scenario_sha256"], s["time_limit_s"]))
    for sid, variants in pairs.items():
        if len(variants) != 1:
            problems.append(f"{sid}: yöntem eşleri farklı girdi/ayar kullanmış")
    return problems


def hash_list(evidence: Path) -> str:
    """Kanıt dizinindeki her dosyanın SHA-256'sı (G-027 devri için)."""
    lines = []
    for p in sorted(evidence.rglob("*")):
        if p.is_file():
            lines.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(evidence).as_posix()}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("evidence")
    p.add_argument("--scenario-root", default=str(REPO_ROOT), help="senaryoların bulunduğu depo kökü")
    p.add_argument("--production-commit")
    p.add_argument("--manifest-sha256")
    p.add_argument("--hash-list", metavar="DOSYA", help="denetim geçerse kanıt hash listesini yaz")
    args = p.parse_args(argv)
    evidence = Path(args.evidence)
    problems = audit(evidence, Path(args.scenario_root), args.production_commit, args.manifest_sha256)
    if problems:
        print(f"G-026 denetimi başarısız: {len(problems)} sorun")
        for msg in problems:
            print(f"  {msg}")
        return 1
    meta = _load(evidence / METADATA_NAME)
    solved = sum(
        1 for rid in meta["completed_runs"]
        if _load(evidence / RUNS_DIR / f"{rid}.json")["result"]["status"] == status.COZULDU
    )
    print(f"G-026 denetimi geçti: 18/18 kayıt, {solved} COZULDU planı yeniden doğrulandı, "
          f"{SUMMARY_NAME}/metadata/ham JSON tutarlı")
    if args.hash_list:
        Path(args.hash_list).write_text(hash_list(evidence), encoding="utf-8", newline="\n")
        print(f"Hash listesi: {args.hash_list}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
