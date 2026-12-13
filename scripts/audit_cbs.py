"""G-028 kanıtını planlayıcı çalıştırmadan kontrol et ve eşleşmiş ölçüleri yaz."""
import argparse
import hashlib
import json
from pathlib import Path
from statistics import median

from mapf.core import load_scenario
from mapf.validate import plan_from_dict, validate
from scripts.compare_cbs import LIMIT, VARIANTS


def check(folder: Path):
    meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    if meta["limit_s"] != LIMIT or list(map(tuple, meta["variants"])) != VARIANTS:
        raise ValueError("Protokol uyuşmazlığı")
    inputs = {p.stem: p for p in Path("scenarios/generated").glob("*-a*-s*.json")}
    results = {v: {} for v in VARIANTS}
    costs = {}
    with (folder / "runs.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            sid, opts = row["scenario"], row["options"]
            variant = (opts["strategy"], opts["heuristic"])
            path = inputs[sid]
            if sid in results[variant] or row["sha256"] != hashlib.sha256(path.read_bytes()).hexdigest():
                raise ValueError(f"{sid}: yinelenen kayıt veya girdi farkı")
            if row["planner"] != "cbs" or row["status"] != row["planner_status"]:
                raise ValueError(f"{sid}: yöntem veya durum farklı")
            stats = row["stats"]
            if row["status"] == "COZULDU":
                report = validate(load_scenario(path), plan_from_dict(row["plan"]))
                if not report.valid or report.soc != row["soc"] or report.makespan != row["makespan"]:
                    raise ValueError(f"{sid}: rota veya maliyet hatası")
                if costs.setdefault(sid, report.soc) != report.soc or not 0 <= stats["runtime_s"] < LIMIT:
                    raise ValueError(f"{sid}: eşleşmiş SoC veya süre hatası")
            elif row["status"] == "ZAMAN_ASIMI":
                if stats["runtime_s"] < LIMIT or any(row[k] is not None for k in ("plan", "soc", "makespan")):
                    raise ValueError(f"{sid}: geçersiz zaman aşımı")
            else:
                raise ValueError(f"{sid}: {row['status']}")
            results[variant][sid] = row
    if len(inputs) != 27 or any(rows.keys() != inputs.keys() for rows in results.values()):
        raise ValueError("Eksik senaryo")
    common = sorted(s for s in inputs if all(rows[s]["soc"] is not None for rows in results.values()))
    print("Ortak çözüm", len(common))
    for variant, rows in results.items():
        times = [r["stats"]["runtime_s"] for r in rows.values() if r["soc"] is not None]
        print(*variant, len(times), "çözüm, medyan (ms)", round(median(times)*1000, 3),
              "ortak toplam (s)", round(sum(rows[s]["stats"]["runtime_s"] for s in common), 4),
              "ortak dallanma", sum(rows[s]["stats"]["high_level_nodes"] for s in common))
    for s in sorted(inputs):
        print(s, *(f"{row[s]['soc']}/{row[s]['stats']['runtime_s']:.5f}/{row[s]['stats']['high_level_nodes']}"
                   for row in results.values()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    check(parser.parse_args().folder)
