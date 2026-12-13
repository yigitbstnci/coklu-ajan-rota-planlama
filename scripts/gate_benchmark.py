"""G-030. Depo kökünde python -m scripts.gate_benchmark MOD YENI_DIZIN."""
import argparse
import hashlib
import json
import platform
import subprocess
from pathlib import Path

from mapf.generation.generator import generate_scenario, scenario_bytes
from mapf.runner import run_scenario

SEEDS = {"baseline": (11, 22, 33), "scheduled": (11, 22, 33, *range(101, 111), *range(201, 211))}
LIMIT = 30


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def run(mode, out):
    if git("status", "--porcelain"):
        raise SystemExit("Temiz çalışma ağacı gerekli")
    options = dict(strategy="cardinal-bypass" if mode == "baseline" else "scheduled", heuristic="bfs")
    out.mkdir(parents=True, exist_ok=False)
    meta = dict(commit=git("rev-parse", "HEAD"), system=platform.platform(),
                python=platform.python_version(), options=options, limit_s=LIMIT)
    (out / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    with (out / "runs.jsonl").open("x", encoding="utf-8") as stream:
        for seed in SEEDS[mode]:
            for n in (12, 16, 20):
                scenario = generate_scenario("bottleneck", n, seed)
                digest = hashlib.sha256(scenario_bytes(scenario)).hexdigest()
                result = run_scenario(scenario, "cbs", LIMIT, options)
                row = dict(seed=seed, agents=n, sha256=digest, **result.to_dict())
                print(json.dumps(row, separators=(",", ":")), file=stream, flush=True)
                print(scenario.id, result.status, result.soc, round(result.wall_time_s, 4), flush=True)
                if result.status not in ("COZULDU", "ZAMAN_ASIMI"):
                    raise RuntimeError(result.error or result.status)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=SEEDS)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    run(args.mode, args.out)
