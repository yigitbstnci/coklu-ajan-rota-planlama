"""G-026: darboğaz harita ailesinin 18 ana koşusunu ortak üretim checkout'unda yürütür.

Planlayıcılar, doğrulayıcı, runner, matris oluşturucu ve senaryolar ``--prod`` ile verilen
temiz üretim checkout'undan yüklenir. Bu betik yalnızca o checkout'un programatik
matrisinden ``map_type == "bottleneck"`` koşularını seçip ortak ``execute`` yürütücüsüne verir.
Manifest silinmez veya değiştirilmez; ortak CLI/şema değiştirilmez.

Kullanım (bu depo kökünden; yollar göreli verilir):
    python scripts/g026/calistir.py --prod ../coklu-ajan-uretim-b5eb4c5 --dry-run
    python scripts/g026/calistir.py --prod ../coklu-ajan-uretim-b5eb4c5 --out docs/hafta-11/kanit/g-026-bottleneck

Koşudan sonra çıktı dizinine ``calistirici.json`` yazılır: bu betiğin yolu, SHA-256'sı,
betiği içeren deponun commit/kirli durumu ve tam çağrı.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

MAP_TYPE = "bottleneck"
METHODS = ("pp", "cbs")
EXPECTED_AGENT_COUNTS = (2, 4, 8)
EXPECTED_SEEDS = (11, 22, 33)
RUNNER_INFO_NAME = "calistirici.json"
TOOL_PATH = Path(__file__).resolve()
TOOL_REPO = TOOL_PATH.parents[2]


def _git(repo: Path, *args: str) -> str | None:
    try:
        out = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout.rstrip("\n")


def load_production(prod: Path):
    """Üretim checkout'undaki ``mapf`` paketini yükler ve gerçekten oradan geldiğini denetler."""
    if not (prod / "mapf" / "__init__.py").is_file():
        raise SystemExit(f"Üretim checkout'u bulunamadı: {prod}")
    sys.path.insert(0, str(prod))
    import importlib  # noqa: PLC0415

    import mapf  # noqa: PLC0415

    # Modül olarak yüklenir: paket ``execute`` adıyla fonksiyonu da dışa aktarır.
    matrix = importlib.import_module("mapf.experiments.matrix")
    execute = importlib.import_module("mapf.experiments.execute")

    loaded = Path(mapf.__file__).resolve().parent
    if loaded != (prod / "mapf").resolve():
        raise SystemExit(f"mapf beklenmeyen yerden yüklendi: {loaded}")
    return matrix, execute


def select_family(specs, map_type: str = MAP_TYPE):
    """Matristen yalnızca bir harita ailesini seçer ve 3 ajan × 3 tohum × 2 yöntem olduğunu denetler."""
    chosen = [s for s in specs if s.group == "main" and s.map_type == map_type]
    combos = sorted((s.agent_count, s.seed, s.method) for s in chosen)
    expected = sorted((n, seed, m) for n in EXPECTED_AGENT_COUNTS for seed in EXPECTED_SEEDS for m in METHODS)
    if combos != expected:
        raise SystemExit(f"{map_type}: beklenen 18 koşu yok; bulunan {combos}")
    scenarios = {s.scenario_id for s in chosen}
    if len(scenarios) != 9:
        raise SystemExit(f"{map_type}: 9 senaryo bekleniyordu, bulunan {len(scenarios)}")
    for sid in scenarios:
        pair = {(s.scenario_path, s.scenario_sha256, s.time_limit_s) for s in chosen if s.scenario_id == sid}
        if len(pair) != 1:
            raise SystemExit(f"{sid}: yöntem eşleri farklı girdi/ayar kullanıyor: {pair}")
    return chosen


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass
    argv = list(sys.argv[1:] if argv is None else argv)
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--prod", required=True, help="temiz ortak üretim checkout'u")
    p.add_argument("--out", help="yeni (boş) çıktı dizini")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--time-limit", type=float, default=30.0)
    args = p.parse_args(argv)
    prod = Path(args.prod).resolve()

    matrix, execute = load_production(prod)
    specs = matrix.build_matrix(prod, groups=("main",), methods=METHODS, time_limit_s=args.time_limit)
    chosen = select_family(specs)
    manifest_bytes = (prod / matrix.DEFAULT_MANIFEST).read_bytes()
    manifest = {"path": matrix.DEFAULT_MANIFEST, "sha256": matrix.sha256_bytes(manifest_bytes)}

    if args.dry_run:
        for s in chosen:
            print(f"{s.run_id:34} {s.method:4} {s.scenario_path}  {s.scenario_sha256}")
        print(
            f"{MAP_TYPE}: {len({s.scenario_id for s in chosen})} senaryo, {len(chosen)} koşu "
            f"(ana matris {len(specs)}); manifest {manifest['sha256']}"
        )
        return 0
    if not args.out:
        p.error("--out gerekli (veya --dry-run)")

    tool_rel = TOOL_PATH.relative_to(TOOL_REPO).as_posix()
    command = ["python", tool_rel, *argv]
    out = Path(args.out)

    def progress(record: dict) -> None:
        res = record["result"]
        cost = "" if res["soc"] is None else f" SoC {res['soc']} makespan {res['makespan']}"
        print(f"{record['run_id']:34} {res['status']}{cost}  plan {record['planning_time_s']}", flush=True)

    try:
        execute.execute(chosen, prod, out, command=command, manifest=manifest, progress=progress)
    finally:
        if (out / execute.METADATA_NAME).is_file():
            porcelain = _git(TOOL_REPO, "status", "--porcelain")
            info = {
                "tool_path": tool_rel,
                "tool_sha256": hashlib.sha256(TOOL_PATH.read_bytes()).hexdigest(),
                "tool_repo_commit": _git(TOOL_REPO, "rev-parse", "HEAD"),
                "tool_repo_dirty": None if porcelain is None else bool(porcelain.strip()),
                "production_commit": _git(prod, "rev-parse", "HEAD"),
                "map_type": MAP_TYPE,
                "selection": "build_matrix(groups=('main',)) içinden map_type == 'bottleneck'",
                "command": command,
                "note": "Bu dosya koşulardan sonra yazılır; metadata/CSV/ham JSON değiştirilmez.",
            }
            (out / RUNNER_INFO_NAME).write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
