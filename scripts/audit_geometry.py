"""G-031 eş girdi, rota, kapı zamanı ve maliyet denetimi."""
import argparse
import hashlib
import json
from math import inf
from pathlib import Path
from statistics import median

from mapf.generation import scenario_bytes
from mapf.planners.gate import schedule
from mapf.validate import plan_from_dict, validate
from scripts.geometry_experiment import LAYOUTS, LIMIT, METHODS, cases


def check(folder):
    meta = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
    if meta["layouts"] != LAYOUTS or meta["options"] != METHODS or meta["limit_s"] != LIMIT:
        raise ValueError("Ayarlar farklı")
    inputs = {s.id: (label, s) for label, s in cases()}
    rows = {}
    with (folder / "runs.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            r = json.loads(line)
            sid, method = key = r["scenario"], r["planner"]
            label, s = inputs[sid]
            if key in rows or method not in METHODS or label != r["layout"]:
                raise ValueError(f"Beklenmeyen kayıt {key}")
            if r["generator"] != s.generator or hashlib.sha256(scenario_bytes(s)).hexdigest() != r["sha256"]:
                raise ValueError(f"Girdi farkı {key}")
            t = r["stats"]["runtime_s"]
            info = r["info"]
            if r["status"] != r["planner_status"] or r["error"] or r["scenario_errors"]:
                raise ValueError(f"Geçersiz planlayıcı sonucu {key}")
            if method == "cbs":
                if info.get("strategy") != "scheduled" or info.get("source") not in ("schedule", "fallback"):
                    raise ValueError(key)
                if info["lower_bound"] is not None:
                    bound = schedule(s, inf)
                    if bound is None or bound.lower_bound != info["lower_bound"]:
                        raise ValueError(f"Alt sınır farkı {key}")
            elif info["priority_order"] != list(range(len(s.agents))):
                raise ValueError(f"PP sırası farklı {key}")
            if r["status"] == "COZULDU":
                plan = plan_from_dict(r["plan"])
                v = validate(s, plan)
                if not (v.valid and v.soc == r["soc"] and v.makespan == r["makespan"] and 0 <= t < LIMIT):
                    raise ValueError(f"Geçersiz rota veya maliyet {key}")
                if info.get("source") == "schedule":
                    if v.soc != info["lower_bound"]:
                        raise ValueError(f"Sınır sağlanmadı {key}")
                    for i, route in plan.items():
                        slot = info["slots"][str(i)]
                        if route[slot] != tuple(info["entrances"][str(i)]):
                            raise ValueError(f"Geçiş zamanı hatalı {key}")
            elif r["status"] in ("ZAMAN_ASIMI", "COZUM_BULUNAMADI"):
                if any(r[k] is not None for k in ("plan", "soc", "makespan")):
                    raise ValueError(f"Başarısız koşuda plan veya maliyet {key}")
                if (t >= LIMIT) != (r["status"] == "ZAMAN_ASIMI"):
                    raise ValueError(f"Süre hatası {key}")
            else:
                raise ValueError(key)
            rows[key] = r
    if len(rows) != 2*len(inputs):
        raise ValueError("Eksik kayıt")
    return [(rows[sid, "pp"], rows[sid, "cbs"]) for sid in inputs]


def results(pairs):
    print("# Geometriye göre sonuçlar\n")
    print("Medyan yalnız çözülen örnekleri kapsar (ms). Δ, ortak çözümlerde PP toplam SoC eksi CBS toplam SoC. "
          "Hızlı sütunu, alt sınırda doğrudan çizelgeyle çözülenleri sayar.\n")
    print("| Düzen | PP | CBS | Hızlı | PP ms | CBS ms | Ortak | Δ |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|")
    for label in LAYOUTS:
        group = [(p, c) for p, c in pairs if p["layout"] == label]
        solved = [[r["stats"]["runtime_s"] for r in col if r["soc"] is not None] for col in zip(*group)]
        times = [f"{median(col)*1000:.2f}" if col else "—" for col in solved]
        cert = sum(c["info"]["source"] == "schedule" for p, c in group)
        diff = [p["soc"]-c["soc"] for p, c in group if p["soc"] and c["soc"]]
        print(f"| {label} | {len(solved[0])}/9 | {len(solved[1])}/9 | {cert} | {times[0]} | {times[1]} | "
              f"{len(diff)} | {sum(diff) if diff else '—'} |")
    print("\n## Eşleşmiş koşular\n")
    print("Durum sütunlarında başarılı koşuların SoC değeri, diğerlerinde sonuç kodu yer alır. "
          "Süreler planlayıcı duvar saatidir (ms).\n")
    print("| Düzen | Ajan | Ajan tohumu | PP | CBS | PP ms | CBS ms | CBS yolu |")
    print("|---|---:|---:|---:|---:|---:|---:|---|")
    for p, c in pairs:
        g = c["generator"]
        print(f"| {c['layout']} | {g['agent_count']} | {g['agent_seed']} | {p['soc'] or p['status']} | "
              f"{c['soc'] or c['status']} | {1000*p['stats']['runtime_s']:.2f} | "
              f"{1000*c['stats']['runtime_s']:.2f} | {c['info']['source']} |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    results(check(parser.parse_args().folder))
