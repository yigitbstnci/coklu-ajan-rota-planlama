"""D-008 kayıtlarını çözüm üretmeden kontrol et ve özetle."""
import argparse
import hashlib
import json
from math import inf
from pathlib import Path
from statistics import median

from mapf.generation.generator import generate_scenario, scenario_bytes
from mapf.planners.gate import schedule
from mapf.validate import plan_from_dict, validate
from scripts.gate_benchmark import LIMIT, SEEDS


def check(folder, mode):
    directory = folder / mode
    meta = json.loads((directory / "metadata.json").read_text(encoding="utf-8"))
    strategy = "scheduled" if mode == "scheduled" else "cardinal-bypass"
    if meta["limit_s"] != LIMIT or meta["options"] != dict(strategy=strategy, heuristic="bfs"):
        raise ValueError("Ayarlar farklı")
    expected = {(seed, n) for seed in SEEDS[mode] for n in (12, 16, 20)}
    rows = {}
    for line in (directory / "runs.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        key = seed, n = row["seed"], row["agents"]
        if key not in expected or key in rows:
            raise ValueError(f"Beklenmeyen veya tekrarlı kayıt {key}")
        s = generate_scenario("bottleneck", n, seed)
        if row["scenario"] != s.id or row["sha256"] != hashlib.sha256(scenario_bytes(s)).hexdigest():
            raise ValueError(f"Girdi farklı {key}")
        info = row["info"]
        if row["planner"] != "cbs" or info["strategy"] != strategy or row["planner_status"] != row["status"]:
            raise ValueError(f"Planlayıcı farklı {key}")
        duration = row["stats"]["runtime_s"]
        base = schedule(s, inf)
        if mode == "scheduled" and info["lower_bound"] != base.lower_bound:
            raise ValueError(f"Alt sınır farklı {key}")
        if mode == "scheduled" and info.get("source") not in ("schedule", "fallback"):
            raise ValueError(f"Arama türü eksik {key}")
        if row["status"] == "COZULDU":
            plan = plan_from_dict(row["plan"])
            report = validate(s, plan)
            if not (report.valid and report.soc == row["soc"] and report.makespan == row["makespan"]
                    and report.soc >= base.lower_bound and 0 <= duration < LIMIT):
                raise ValueError(f"Geçersiz çözüm {key}")
            if mode == "scheduled" and info["source"] == "schedule":
                slots = {str(i): path.index(base.gate) for i, path in plan.items()}
                if (slots != info["slots"] or report.soc != base.lower_bound
                        or list(base.gate) != info["gate"] or any(p.count(base.gate) != 1 for p in plan.values())):
                    raise ValueError(f"Çizelge ile rota uyuşmuyor {key}")
        elif row["status"] == "ZAMAN_ASIMI":
            if info.get("source") == "schedule" or not duration >= LIMIT or any(row[k] is not None for k in ("plan", "soc", "makespan")):
                raise ValueError(f"Süre aşımı kaydı hatalı {key}")
        else:
            raise ValueError(f"Beklenmeyen durum {key}")
        rows[key] = row
    if rows.keys() != expected:
        raise ValueError("Eksik koşu")
    return rows


def report(folder):
    base = check(folder, "baseline")
    new = check(folder, "scheduled")
    for k, row in base.items():
        if row["soc"] is not None and new[k]["soc"] not in (None, row["soc"]):
            raise ValueError(f"Eşleşmiş maliyet farkı {k}")
    print("# Tek kapı deney sonuçları\n")
    print("Medyan yalnız başarılı planlama sürelerinden hesaplandı. ZA, 30 saniye içinde plan bulunamadığını gösterir.\n")
    print("| Yöntem | Tohum | Ajan | Başarı | Medyan (ms) | ZA tohumları |")
    print("|---|---|---:|---:|---:|---|")
    for name, rows, seeds in [("CBS", base, SEEDS["baseline"]), ("Çizelge", new, SEEDS["baseline"]),
                              ("Çizelge", new, range(101, 111)), ("Çizelge", new, range(201, 211))]:
        for n in (12, 16, 20):
            failed = [s for s in seeds if rows[s, n]["soc"] is None]
            times = [rows[s, n]["stats"]["runtime_s"] for s in seeds if s not in failed]
            ms = f"{1000*median(times):.2f}" if times else "—"
            label = "11, 22, 33" if len(seeds) == 3 else f"{seeds[0]}–{seeds[-1]}"
            print(f"| {name} | {label} | {n} | {len(times)}/{len(seeds)} | {ms} | "
                  f"{', '.join(map(str, failed)) or '—'} |")
    print("\n## Ortak girdiler\n")
    print("| Senaryo | CBS (sn) | Çizelge (sn) | CBS SoC | Çizelge SoC | Alt sınır |")
    print("|---|---:|---:|---:|---:|---:|")
    for k, b in sorted(base.items()):
        r = new[k]
        print(f"| {b['scenario']} | {b['stats']['runtime_s']:.4f} | {r['stats']['runtime_s']:.4f} | "
              f"{b['soc'] or 'ZA'} | {r['soc'] or 'ZA'} | {r['info']['lower_bound']} |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    report(parser.parse_args().folder)
