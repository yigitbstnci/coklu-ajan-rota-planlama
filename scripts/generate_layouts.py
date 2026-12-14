"""Örnek: python -m scripts.generate_layouts warehouse yeni --map-seeds 42 43 --agent-seeds 101 102"""
import argparse
import hashlib
import json
from itertools import product
from pathlib import Path

from mapf.generation import PARAMETRIC_TYPES, generate_scenario, scenario_bytes


def batch(out, kinds, counts, maps, placements, **options):
    items = []
    for kind, n, m, a in product(kinds, counts, maps, placements):
        scenario = generate_scenario(kind, n, map_seed=m, agent_seed=a, **options)
        data = scenario_bytes(scenario)
        items.append((scenario, data))
    if not items or len({s.id for s, _ in items}) != len(items):
        raise ValueError("Boş veya tekrarlı matris")
    out.mkdir(parents=True, exist_ok=False)
    records = []
    for s, data in items:
        name = s.id + ".json"
        (out / name).write_bytes(data)
        records.append(dict(file=name, sha256=hashlib.sha256(data).hexdigest(), **s.generator))
    (out / "manifest.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
    return records


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("family", choices=(*PARAMETRIC_TYPES, "all"))
    p.add_argument("out", type=Path)
    p.add_argument("--counts", nargs="+", type=int, default=[20])
    p.add_argument("--map-seeds", nargs="+", type=int, required=True)
    p.add_argument("--agent-seeds", nargs="+", type=int, required=True)
    p.add_argument("--options", type=json.loads, default={}, help='Örn. \'{"corridor_length": 5}\'')
    args = p.parse_args()
    if not isinstance(args.options, dict) or {"seed", "map_seed", "agent_seed", "agent_count", "map_type"} & args.options.keys():
        p.error("--options yalnızca harita parametreleri içeren JSON nesnesi olmalı")
    kinds = PARAMETRIC_TYPES if args.family == "all" else [args.family]
    try:
        rows = batch(args.out, kinds, args.counts, args.map_seeds, args.agent_seeds, **args.options)
    except (ValueError, RuntimeError, FileExistsError, TypeError) as exc:
        p.error(str(exc))
    print(len(rows), "senaryo,", len({r["geometry_sha256"] for r in rows}), "geometri")


if __name__ == "__main__":
    main()
