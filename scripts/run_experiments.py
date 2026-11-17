"""G-005 deney matrisini listeler, koşar, denetler ve özetler.

Kullanım (depo kökünden):
    python scripts/run_experiments.py --dry-run                      # 6 pilot + 54 ana = 60 koşu
    python scripts/run_experiments.py --group pilot --methods pp     # PP pilot doğrulama koşusu
    python scripts/run_experiments.py --group pilot --out deney-ciktilari/ornek
    python scripts/run_experiments.py --verify deney-ciktilari/ornek
    python scripts/run_experiments.py --summarize deney-ciktilari/ornek

Çıkış kodu: 0 = başarılı, 1 = deney hatası (eksik planlayıcı, hash uyuşmazlığı, dolu dizin, tutarsız çıktı).
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mapf.experiments import (  # noqa: E402
    METHODS,
    ExperimentError,
    build_matrix,
    execute,
    format_summary,
    read_summary,
    verify_output,
)
from mapf.experiments.matrix import DEFAULT_MANIFEST, DEFAULT_TIME_LIMIT_S, sha256_bytes  # noqa: E402

DEFAULT_OUT_ROOT = "deney-ciktilari"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="koşmadan listele ve denetle")
    mode.add_argument("--verify", metavar="DIZIN", help="çıktı dizininin tutarlılığını denetle")
    mode.add_argument("--summarize", metavar="DIZIN", help="çıktı dizinini özetle")
    p.add_argument("--group", choices=("all", "pilot", "main"), default="all", help="varsayılan: all")
    p.add_argument("--methods", nargs="+", default=list(METHODS), metavar="YONTEM", help="varsayılan: pp cbs")
    p.add_argument("--manifest", default=DEFAULT_MANIFEST, help=f"varsayılan: {DEFAULT_MANIFEST}")
    p.add_argument("--time-limit", type=float, default=DEFAULT_TIME_LIMIT_S, metavar="SN", help="varsayılan: 30")
    p.add_argument("--out", metavar="DIZIN", help=f"çıktı dizini (varsayılan: {DEFAULT_OUT_ROOT}/<UTC zaman>-<grup>)")
    return p


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass
    args = build_parser().parse_args(argv)
    try:
        if args.verify:
            problems = verify_output(args.verify)
            if problems:
                print(f"{len(problems)} tutarsızlık:")
                for p in problems:
                    print(f"  {p}")
                return 1
            print(f"{args.verify}: metadata, summary.csv ve ham JSON tutarlı")
            return 0
        if args.summarize:
            print(format_summary(read_summary(args.summarize), tuple(args.methods)))
            return 0

        groups = ("pilot", "main") if args.group == "all" else (args.group,)
        specs = build_matrix(
            REPO_ROOT,
            manifest_path=args.manifest,
            methods=tuple(args.methods),
            groups=groups,
            time_limit_s=args.time_limit,
        )
        if args.dry_run:
            for s in specs:
                print(f"{s.run_id:40} {s.group:5} {s.method:4} {s.scenario_path}  {s.scenario_sha256[:12]}")
            by_group = {g: sum(1 for s in specs if s.group == g) for g in groups}
            parts = ", ".join(f"{g} {n}" for g, n in by_group.items())
            print(f"Toplam {len(specs)} koşu ({parts}); yöntem eşleri aynı senaryo hash'ini kullanıyor.")
            return 0

        manifest = None
        if "main" in groups:
            data = (REPO_ROOT / args.manifest).read_bytes()
            manifest = {"path": args.manifest, "sha256": sha256_bytes(data)}
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        out = Path(args.out) if args.out else REPO_ROOT / DEFAULT_OUT_ROOT / f"{stamp}-{args.group}"
        command = ["python", "scripts/run_experiments.py", *(argv if argv is not None else sys.argv[1:])]

        def progress(record: dict) -> None:
            res = record["result"]
            cost = "" if res["soc"] is None else f" SoC {res['soc']} makespan {res['makespan']}"
            print(f"{record['run_id']:40} {res['status']}{cost}", flush=True)

        execute(specs, REPO_ROOT, out, command=command, manifest=manifest, progress=progress)
        print(f"Çıktı: {out}")
        print(format_summary(read_summary(out), tuple(args.methods)))
        return 0
    except ExperimentError as exc:
        print(f"Deney hatası: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
