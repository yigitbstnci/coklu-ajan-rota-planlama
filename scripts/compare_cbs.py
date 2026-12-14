"""G-028: Depo kökünde python -m scripts.compare_cbs YENI_DIZIN."""
import argparse
import hashlib
import json
import platform
import subprocess
from pathlib import Path

from mapf.core.scenario import load_scenario
from mapf.runner import run_scenario

# D-006 matrisi yeni CLI seçeneklerinden bağımsızdır.
STRATEGIES = ("first", "first-cache", "cardinal", "cardinal-bypass")
VARIANTS = [(s, "manhattan") for s in STRATEGIES] + [("cardinal-bypass", "bfs")]
LIMIT = 30


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    out = parser.parse_args().out
    if git("status", "--porcelain"):
        parser.error("Temiz çalışma ağacı gerekli")
    files = sorted(Path("scenarios/generated").glob("*-a*-s*.json"))
    if len(files) != 27:
        parser.error("27 ana senaryo bekleniyor")
    out.mkdir(parents=True, exist_ok=False)
    metadata = dict(commit=git("rev-parse", "HEAD"), system=platform.platform(),
                    python=platform.python_version(), limit_s=LIMIT, variants=VARIANTS)
    (out / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    with (out / "runs.jsonl").open("x", encoding="utf-8") as stream:
        for i, path in enumerate(files):
            scenario = load_scenario(path)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            costs = set()
            offset = i % len(VARIANTS)
            for strategy, heuristic in VARIANTS[offset:] + VARIANTS[:offset]:
                options = dict(strategy=strategy, heuristic=heuristic)
                result = run_scenario(scenario, "cbs", LIMIT, options)
                row = dict(options=options, sha256=digest, **result.to_dict())
                print(json.dumps(row, separators=(",", ":")), file=stream, flush=True)
                print(scenario.id, strategy, heuristic, result.status, result.soc,
                      round(result.wall_time_s, 4), flush=True)
                if result.status == "COZULDU":
                    costs.add(result.soc)
                if result.status not in ("COZULDU", "ZAMAN_ASIMI") or len(costs) > 1:
                    raise RuntimeError(f"{scenario.id}: {result.status}, SoC={costs}")


if __name__ == "__main__":
    main()
