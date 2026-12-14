"""G-031. python -m scripts.geometry_experiment YENI_DIZIN"""
import argparse
import hashlib
import json
import platform
import subprocess
from pathlib import Path

from mapf.generation import generate_scenario, scenario_bytes
from mapf.runner import run_scenario

LAYOUTS = {
    "center": dict(wall_x=16, door_y=16, corridor_length=1),
    "offset": dict(wall_x=16, door_y=7, corridor_length=1),
    "shift": dict(wall_x=10, door_y=16, corridor_length=1),
    "long": dict(wall_x=14, door_y=16, corridor_length=5),
    "double": dict(wall_x=16, corridor_length=1, door_count=2),
    "parallel": dict(wall_x=14, corridor_length=5, door_count=2),
}
METHODS = {"pp": dict(heuristic="manhattan", priority="id"),
           "cbs": dict(heuristic="bfs", strategy="scheduled")}
LIMIT = 30


def cases():
    for seed in (101, 102, 103):
        for n in (12, 16, 20):
            agents = None
            for key, opts in LAYOUTS.items():
                s = generate_scenario("bottleneck", n, map_seed=42, agent_seed=seed,
                                      placement_width=8, **opts)
                if agents is not None and agents != s.agents:
                    raise ValueError("Eşleşmeyen yerleşim")
                agents = s.agents
                yield key, s


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def run(out):
    if git("status", "--porcelain"):
        raise SystemExit("Temiz çalışma ağacı gerekli")
    out.mkdir(parents=True, exist_ok=False)
    meta = dict(commit=git("rev-parse", "HEAD"), system=platform.platform(), python=platform.python_version(),
                layouts=LAYOUTS, options=METHODS, limit_s=LIMIT, map_seed=42, placement_width=8)
    (out / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    with (out / "runs.jsonl").open("x", encoding="utf-8") as stream:
        for i, (key, s) in enumerate(cases()):
            digest = hashlib.sha256(scenario_bytes(s)).hexdigest()
            for planner in (list(METHODS) if i % 2 == 0 else list(reversed(METHODS))):
                result = run_scenario(s, planner, LIMIT, METHODS[planner])
                row = dict(layout=key, generator=s.generator, sha256=digest, **result.to_dict())
                print(json.dumps(row, separators=(",", ":")), file=stream, flush=True)
                print(key, s.id, planner, result.status, result.soc, round(result.wall_time_s, 3), flush=True)
                if result.status not in ("COZULDU", "ZAMAN_ASIMI", "COZUM_BULUNAMADI"):
                    raise RuntimeError(result.error or result.status)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    run(parser.parse_args().out)
