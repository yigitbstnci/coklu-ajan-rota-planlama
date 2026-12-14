"""Komut satırı: bir senaryoyu planla, doğrula ve göster.

Örnekler:
    python -m mapf scenarios/S-001.json --agents 0            # S-001'in A ajanı
    python -m mapf scenarios/S-001.json --agents 1 --frames   # B ajanı, her zaman adımı
    python -m mapf scenarios/S-001.json --agents 0 --json sonuc.json
    python -m mapf scenarios/S-001.json --planner pp --frames
    python -m mapf scenarios/S-001.json --planner cbs --frames

Varsayılan tek ajan yolu için ``--agents`` ile bir ajan seçilebilir.
Birden çok ajanı birlikte planlamak için ``--planner pp`` veya ``--planner cbs`` kullanılır.

Çıkış kodu: 0 = koşu tamamlandı (COZULDU, COZUM_BULUNAMADI, ZAMAN_ASIMI);
1 = GECERSIZ_SENARYO, GECERSIZ_CIKTI veya HATA; 2 = dosya/argüman hatası.
"""

from __future__ import annotations

import argparse
import json
import sys

from mapf.core import status
from mapf.core.scenario import Agent, Scenario, ScenarioFormatError, load_scenario
from mapf.planners import PLANNERS, cbs
from mapf.planners.single_agent import single_agent_error
from mapf.runner import RunResult, run_scenario, select_agents
from mapf.search.heuristics import NAMES as HEURISTICS

OK_STATUSES = {status.COZULDU, status.COZUM_BULUNAMADI, status.ZAMAN_ASIMI}


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python -m mapf", description="Çoklu ajan rota planlama: planla, doğrula, göster.")
    p.add_argument("scenario", help="Senaryo JSON dosyası (örn. scenarios/S-001.json)")
    p.add_argument("--planner", choices=sorted(PLANNERS), default="tek", help="Koordinatör (varsayılan: tek)")
    p.add_argument("--agents", type=int, nargs="+", metavar="ID", help="Yalnızca bu ajanları planla (örn. --agents 0)")
    p.add_argument("--heuristic", choices=HEURISTICS, default="manhattan", help="A* sezgiseli (varsayılan: manhattan)")
    p.add_argument("--cbs-strategy", choices=cbs.STRATEGIES, help="CBS çatışma seçimi (varsayılan: first)")
    p.add_argument("--priority", metavar="SIRA", help="PP öncelik sırası: id (varsayılan) veya longest_first")
    p.add_argument("--time-limit", type=float, default=30.0, metavar="SN", help="Süre sınırı, saniye (varsayılan: 30)")
    p.add_argument("--frames", action="store_true", help="Her zaman adımında haritayı çiz")
    p.add_argument("--json", metavar="DOSYA", help="Sonucu JSON olarak bu dosyaya yaz")
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.cbs_strategy and args.planner != "cbs":
        parser.error("--cbs-strategy yalnızca --planner cbs ile kullanılabilir")
    if args.priority is not None:
        if args.planner != "pp":
            parser.error("--priority yalnızca --planner pp ile kullanılabilir")
        from mapf.planners.prioritized import PRIORITIES

        if args.priority not in PRIORITIES:
            parser.error(f"Bilinmeyen öncelik: {args.priority!r}; seçenekler: {', '.join(PRIORITIES)}")
    try:
        scenario = load_scenario(args.scenario)
        if args.agents is not None:
            scenario = select_agents(scenario, args.agents)
    except FileNotFoundError:
        print(f"Dosya bulunamadı: {args.scenario}", file=sys.stderr)
        return 2
    except (ScenarioFormatError, ValueError) as exc:
        print(f"Senaryo okunamadı: {exc}", file=sys.stderr)
        return 2

    if args.planner == "tek":
        error = single_agent_error(scenario)
        if error:
            print(error, file=sys.stderr)
            return 2

    options = {"heuristic": args.heuristic}
    if args.planner == "pp":
        options["priority"] = args.priority or "id"
    if args.cbs_strategy:
        options["strategy"] = args.cbs_strategy
    result = run_scenario(scenario, args.planner, args.time_limit, options)
    print(render(scenario, result, options, frames=args.frames))

    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(result.to_dict(), f, ensure_ascii=False, indent=2)
        print(f"\nJSON yazıldı: {args.json}")

    return 0 if result.status in OK_STATUSES else 1


# ---- gösterim ------------------------------------------------------------------


def _initial(agent: Agent) -> str:
    return (agent.label or str(agent.id))[0]


def _marks(scenario: Scenario) -> tuple[dict, dict]:
    starts = {a.start: _initial(a).upper() for a in scenario.agents}
    goals = {a.goal: _initial(a).lower() for a in scenario.agents}
    return starts, goals


def render(scenario: Scenario, result: RunResult, options: dict, frames: bool = False) -> str:
    grid = scenario.grid
    details = f"sezgisel: {options['heuristic']}"
    if options.get("strategy") == "scheduled":
        details = f"geri dönüş sezgiseli: {options['heuristic']}"
    if "strategy" in options:
        details += f", strateji: {options['strategy']}"
    if "priority" in options:
        details += f", öncelik: {options['priority']}"
    out = [
        f"Senaryo: {scenario.id} ({grid.width}x{grid.height}, {len(scenario.agents)} ajan)",
        f"Planlayıcı: {result.planner} ({details})",
        "",
        "Harita (büyük harf = başlangıç, küçük harf = hedef):",
    ]
    starts, goals = _marks(scenario)
    out.append(_indent(grid.render({**goals, **starts})))
    out += ["", f"Sonuç: {result.status}"]
    if result.known_unsolvable:
        # Senaryo etiketi; koşunun sonucunu değiştirmez (K-009).
        out.append("  Senaryo etiketi: kanıtlı çözümsüz (known_unsolvable)")

    if result.status == status.COZULDU:
        out.append(f"  SoC = {result.soc}, makespan = {result.makespan}")
    if result.scenario_errors:
        out += [f"  {e}" for e in result.scenario_errors]
    if result.error:
        out.append(f"  {result.error}")
    if result.report and not result.report.valid:
        out += [f"  ihlal: {v.to_dict()}" for v in result.report.violations]

    pr = result.planner_result
    if pr and pr.info.get("strategy") == "scheduled":
        out.append(f"Arama: {pr.info['source']}, SoC alt sınırı: {pr.info['lower_bound']}, "
                   f"çizelge denemesi: {pr.info['attempts']}, sabit süreli arama: {pr.stats.get('fixed_calls', 0)}")
    if pr:
        s = pr.stats
        out.append(
            f"  Planlama süresi: {s.get('runtime_s', 0) * 1000:.2f} ms, A* çağrısı: {s.get('low_level_calls', 0)}, "
            f"genişletilen düğüm: {s.get('low_level_expanded', 0)}"
        )
        if s.get("high_level_nodes") is not None:
            tree_stats = f"  Kısıt ağacı: genişletilen {s['high_level_nodes']}"
            if "high_level_generated" in s:
                tree_stats += f", üretilen {s['high_level_generated']}"
            out.append(tree_stats)
        if pr.info.get("failed_agent") is not None:
            failed = next(a for a in scenario.agents if a.id == pr.info["failed_agent"])
            label = "Süre dolduğunda planlanan ajan" if pr.status == status.ZAMAN_ASIMI else "Yol bulunamayan ajan"
            order = f" (öncelik sırası: {pr.info['priority_order']})" if "priority_order" in pr.info else ""
            out.append(f"  {label}: {failed.label}{order}")

    if result.status == status.COZULDU:
        out += ["", "Rotalar:"] + _path_table(scenario, pr.plan)
        if len(scenario.agents) == 1:
            out += ["", "Rota haritada (* = geçilen hücre):", _indent(_trace(scenario, pr.plan))]
        if frames:
            out += ["", "Zaman adımları:"] + _frames(scenario, pr.plan)
    return "\n".join(out)


def _indent(text: str) -> str:
    return "\n".join("  " + line for line in text.splitlines())


def _at(path, t):
    return path[t] if t < len(path) else path[-1]


def _path_table(scenario: Scenario, plan: dict) -> list[str]:
    agents = sorted(scenario.agents, key=lambda a: a.id)
    horizon = max(len(p) for p in plan.values())
    cols = [f"{a.label:^8}" for a in agents]
    lines = ["   t | " + " | ".join(cols)]
    for t in range(horizon):
        cells = []
        for a in agents:
            path = plan[a.id]
            c = _at(path, t)
            mark = "" if t < len(path) else "."  # nokta: rota bitti, hedefte bekliyor
            cells.append(f"{f'({c[0]},{c[1]}){mark}':^8}")
        lines.append(f"  {t:>2} | " + " | ".join(cells))
    return lines


def _trace(scenario: Scenario, plan: dict) -> str:
    starts, goals = _marks(scenario)
    marks = {c: "*" for p in plan.values() for c in p}
    marks.update(goals)
    marks.update(starts)
    return scenario.grid.render(marks)


def _frames(scenario: Scenario, plan: dict) -> list[str]:
    agents = sorted(scenario.agents, key=lambda a: a.id)
    horizon = max(len(p) for p in plan.values())
    lines = []
    for t in range(horizon):
        marks = {_at(plan[a.id], t): _initial(a).upper() for a in agents}
        lines.append(f"  t = {t}")
        lines.append(_indent(_indent(scenario.grid.render(marks))))
    return lines


if __name__ == "__main__":
    sys.exit(main())
