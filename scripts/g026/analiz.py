"""G-026: darboğaz ailesi sonuç tablosu ve üç grafiği ham JSON kayıtlarından üretir.

Çıktılar (zaman damgası yok; aynı kanıt aynı baytları verir):
    <out>/sonuclar.md      ajan sayısı × yöntem tablosu, koşu tablosu, eşleşmiş maliyet tablosu
    <out>/sonuclar.json    aynı özetin makinece okunur hâli
    <out>/basari.svg       başarı oranı
    <out>/sure.svg         başarılı koşuların planlama süresi medyanı (log ölçek)
    <out>/soc-farki.svg    ortak çözümlerde SoC_PP − SoC_CBS

Kurallar (G-005, #72):
- Başarı = COZULDU / geçerli girdili koşu; GECERSIZ_SENARYO paydaya girmez, ayrı sayılır.
- Planlama süresi = ``planning_time_s`` (yalnızca planlayıcı). Medyan yalnızca başarılı
  koşulardan; örnek ve zaman aşımı sayısı yanında verilir. Başarı yoksa medyan yok.
- SoC/makespan yalnızca doğrulanmış planda; fark yalnızca iki yöntemin de çözdüğü senaryoda.
- PP üst seviye sayacı uygulanamaz (boş), sıfır değildir.

Kullanım:
    python scripts/g026/analiz.py docs/hafta-11/kanit/g-026-bottleneck --out docs/hafta-11/g-026
    python scripts/g026/analiz.py docs/hafta-11/kanit/g-026-bottleneck --out docs/hafta-11/g-026 --check
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mapf.core import status  # noqa: E402

METHODS = ("pp", "cbs")
METHOD_LABEL = {"pp": "PP", "cbs": "CBS"}
COLORS = {"pp": "#2a6fdb", "cbs": "#d9822b"}
AGENT_COUNTS = (2, 4, 8)
NA = "—"


# ---- veri ---------------------------------------------------------------------


def load_records(evidence: Path) -> list[dict[str, Any]]:
    meta = json.loads((evidence / "metadata.json").read_text(encoding="utf-8"))
    records = []
    for rid in meta["completed_runs"]:
        rec = json.loads((evidence / "runs" / f"{rid}.json").read_text(encoding="utf-8"))
        spec, res = rec["spec"], rec["result"]
        stats = res.get("stats") or {}
        records.append(
            {
                "run_id": rid,
                "scenario_id": spec["scenario_id"],
                "agent_count": spec["agent_count"],
                "seed": spec["seed"],
                "method": spec["method"],
                "status": res["status"],
                "known_unsolvable": res["known_unsolvable"],
                "planning_time_s": rec["planning_time_s"],
                "soc": res["soc"],
                "makespan": res["makespan"],
                "low_level_expanded": stats.get("low_level_expanded"),
                "low_level_calls": stats.get("low_level_calls"),
                "high_level_nodes": stats.get("high_level_nodes"),
                "high_level_generated": stats.get("high_level_generated"),
            }
        )
    return records


def _median(values: list[float]) -> float | None:
    return statistics.median(values) if values else None


def summarize(records: list[dict[str, Any]]) -> dict[str, Any]:
    groups = []
    for n in AGENT_COUNTS:
        for m in METHODS:
            rows = [r for r in records if r["agent_count"] == n and r["method"] == m]
            counts = {s: sum(r["status"] == s for r in rows) for s in status.ALL}
            denominator = sum(v for s, v in counts.items() if s != status.GECERSIZ_SENARYO)
            solved = [r for r in rows if r["status"] == status.COZULDU]
            ran = [r for r in rows if r["low_level_expanded"] is not None]
            groups.append(
                {
                    "agent_count": n,
                    "method": m,
                    "runs": len(rows),
                    "solved": len(solved),
                    "denominator": denominator,
                    "success_rate": len(solved) / denominator if denominator else None,
                    "invalid_input": counts[status.GECERSIZ_SENARYO],
                    "timeouts": counts[status.ZAMAN_ASIMI],
                    "statuses": {s: v for s, v in counts.items() if v},
                    "median_planning_time_s_solved": _median([r["planning_time_s"] for r in solved]),
                    "median_soc_solved": _median([r["soc"] for r in solved]),
                    "median_makespan_solved": _median([r["makespan"] for r in solved]),
                    "median_low_level_expanded": _median([r["low_level_expanded"] for r in ran]),
                    "median_high_level_nodes": (
                        None if m == "pp" else _median([r["high_level_nodes"] for r in ran if r["high_level_nodes"] is not None])
                    ),
                }
            )
    matched = []
    by_scenario: dict[str, dict[str, dict]] = {}
    for r in records:
        by_scenario.setdefault(r["scenario_id"], {})[r["method"]] = r
    for sid in sorted(by_scenario, key=lambda s: (by_scenario[s]["pp"]["agent_count"], by_scenario[s]["pp"]["seed"])):
        pair = by_scenario[sid]
        if all(pair[m]["status"] == status.COZULDU for m in METHODS):
            matched.append(
                {
                    "scenario_id": sid,
                    "agent_count": pair["pp"]["agent_count"],
                    "seed": pair["pp"]["seed"],
                    "soc_pp": pair["pp"]["soc"],
                    "soc_cbs": pair["cbs"]["soc"],
                    "soc_diff_pp_minus_cbs": pair["pp"]["soc"] - pair["cbs"]["soc"],
                    "makespan_pp": pair["pp"]["makespan"],
                    "makespan_cbs": pair["cbs"]["makespan"],
                    "makespan_diff_pp_minus_cbs": pair["pp"]["makespan"] - pair["cbs"]["makespan"],
                }
            )
    return {"groups": groups, "matched": matched, "runs": records}


# ---- markdown -------------------------------------------------------------------


def _fmt(v: Any, digits: int = 4) -> str:
    if v is None:
        return NA
    if isinstance(v, bool):
        return "evet" if v else "hayır"
    if isinstance(v, float):
        if v != 0 and abs(v) < 10 ** -digits:
            return f"{v:.2e}"
        return f"{v:.{digits}f}".rstrip("0").rstrip(".") if not v.is_integer() else str(int(v))
    return str(v)


def to_markdown(summary: dict[str, Any]) -> str:
    out = [
        "<!-- scripts/g026/analiz.py tarafından ham JSON'dan üretildi; elle düzenlemeyin. -->",
        "",
        "### Ajan sayısı × yöntem",
        "",
        "Başarı = COZULDU / geçerli girdili koşu. Süre medyanı yalnızca başarılı koşulardan (s). "
        "SoC/makespan medyanı yalnızca çözülen koşulardan. `—`: uygulanamaz veya veri yok.",
        "",
        "| Ajan | Yöntem | Koşu | Başarı | Oran | Zaman aşımı | Durumlar | Medyan planlama (s), n | "
        "Medyan SoC | Medyan makespan | Medyan A* genişletme | Medyan CBS üst düğüm |",
        "| ---: | --- | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for g in summary["groups"]:
        statuses = ", ".join(f"{k} {v}" for k, v in g["statuses"].items())
        out.append(
            f"| {g['agent_count']} | {METHOD_LABEL[g['method']]} | {g['runs']} | {g['solved']}/{g['denominator']} | "
            f"{_fmt(g['success_rate'], 2)} | {g['timeouts']} | {statuses} | "
            f"{_fmt(g['median_planning_time_s_solved'], 4)}, n={g['solved']} | {_fmt(g['median_soc_solved'])} | "
            f"{_fmt(g['median_makespan_solved'])} | {_fmt(g['median_low_level_expanded'])} | "
            f"{'uygulanamaz' if g['method'] == 'pp' else _fmt(g['median_high_level_nodes'])} |"
        )
    out += [
        "",
        "### Koşular",
        "",
        "| Koşu | Durum | Planlama (s) | SoC | Makespan | A* çağrı | A* genişletme | CBS üst düğüm | CBS üretilen |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in summary["runs"]:
        hl = "uygulanamaz" if r["method"] == "pp" else _fmt(r["high_level_nodes"])
        hg = "uygulanamaz" if r["method"] == "pp" else _fmt(r["high_level_generated"])
        out.append(
            f"| `{r['run_id']}` | {r['status']} | {_fmt(r['planning_time_s'], 4)} | {_fmt(r['soc'])} | "
            f"{_fmt(r['makespan'])} | {_fmt(r['low_level_calls'])} | {_fmt(r['low_level_expanded'])} | {hl} | {hg} |"
        )
    out += ["", "### Ortak çözümlerde maliyet farkı (PP − CBS)", ""]
    if summary["matched"]:
        out += [
            "| Senaryo | SoC PP | SoC CBS | Fark | Makespan PP | Makespan CBS | Fark |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
        for m in summary["matched"]:
            out.append(
                f"| `{m['scenario_id']}` | {m['soc_pp']} | {m['soc_cbs']} | {m['soc_diff_pp_minus_cbs']} | "
                f"{m['makespan_pp']} | {m['makespan_cbs']} | {m['makespan_diff_pp_minus_cbs']} |"
            )
    else:
        out.append("Karşılaştırılamadı: iki yöntemin de çözdüğü senaryo yok.")
    return "\n".join(out) + "\n"


# ---- svg ------------------------------------------------------------------------

W, H = 640, 380
LEFT, RIGHT, TOP, BOTTOM = 70, 20, 50, 70


def _svg(title: str, body: list[str], note: str) -> str:
    head = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        'font-family="DejaVu Sans, Arial, sans-serif" font-size="12">',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2}" y="22" text-anchor="middle" font-size="15" font-weight="bold">{title}</text>',
    ]
    tail = [f'<text x="{W / 2}" y="{H - 10}" text-anchor="middle" font-size="11" fill="#444">{note}</text>', "</svg>"]
    return "\n".join(head + body + tail) + "\n"


def _legend(x: float, y: float) -> list[str]:
    parts = []
    for i, m in enumerate(METHODS):
        parts.append(f'<rect x="{x + i * 70}" y="{y - 10}" width="12" height="12" fill="{COLORS[m]}"/>')
        parts.append(f'<text x="{x + i * 70 + 16}" y="{y}">{METHOD_LABEL[m]}</text>')
    return parts


def _grouped_bars(summary, value_fn, y_of, label_fn, missing_text):
    """x: ajan sayısı; her grupta PP ve CBS çubuğu. Değer yoksa çubuk yerine yazı."""
    plot_w = W - LEFT - RIGHT
    group_w = plot_w / len(AGENT_COUNTS)
    bar_w = 46
    base = H - BOTTOM
    body = []
    for gi, n in enumerate(AGENT_COUNTS):
        cx = LEFT + group_w * (gi + 0.5)
        body.append(f'<text x="{cx}" y="{base + 20}" text-anchor="middle">{n} ajan</text>')
        for mi, m in enumerate(METHODS):
            g = next(g for g in summary["groups"] if g["agent_count"] == n and g["method"] == m)
            x = cx + (mi - 1) * (bar_w + 6) + 3
            v = value_fn(g)
            if v is None:
                body.append(
                    f'<text x="{x + bar_w / 2}" y="{base - 8}" text-anchor="middle" font-size="10" '
                    f'fill="{COLORS[m]}">{missing_text}</text>'
                )
            else:
                y = y_of(v)
                body.append(
                    f'<rect x="{x}" y="{y:.2f}" width="{bar_w}" height="{base - y:.2f}" fill="{COLORS[m]}"/>'
                )
                body.append(f'<text x="{x + bar_w / 2}" y="{y - 4:.2f}" text-anchor="middle" font-size="10">{v_label(v)}</text>')
            body.append(
                f'<text x="{x + bar_w / 2}" y="{base + 36}" text-anchor="middle" font-size="9" fill="#444">'
                f"{label_fn(g)}</text>"
            )
    return body


def v_label(v: float) -> str:
    if v >= 100:
        return f"{v:.0f}"
    if v >= 1:
        return f"{v:.2f}"
    return f"{v:.3g}"


def _axes(y_label: str, ticks: list[tuple[float, str]]) -> list[str]:
    base = H - BOTTOM
    body = [
        f'<line x1="{LEFT}" y1="{TOP}" x2="{LEFT}" y2="{base}" stroke="#333"/>',
        f'<line x1="{LEFT}" y1="{base}" x2="{W - RIGHT}" y2="{base}" stroke="#333"/>',
        f'<text x="18" y="{(TOP + base) / 2}" transform="rotate(-90 18 {(TOP + base) / 2})" '
        f'text-anchor="middle">{y_label}</text>',
    ]
    for y, label in ticks:
        body.append(f'<line x1="{LEFT - 4}" y1="{y:.2f}" x2="{W - RIGHT}" y2="{y:.2f}" stroke="#ddd"/>')
        body.append(f'<text x="{LEFT - 8}" y="{y + 4:.2f}" text-anchor="end" font-size="10">{label}</text>')
    return body


def success_svg(summary) -> str:
    base, top = H - BOTTOM, TOP + 10

    def y_of(v):
        return base - v * (base - top)

    ticks = [(y_of(t / 4), f"{t * 25}%") for t in range(5)]
    body = _axes("Başarı oranı (COZULDU / geçerli girdi)", ticks)
    body += _grouped_bars(
        summary,
        lambda g: g["success_rate"],
        y_of,
        lambda g: f"{g['solved']}/{g['denominator']}, ZA {g['timeouts']}",
        "veri yok",
    )
    body += _legend(W - RIGHT - 140, TOP - 8)
    return _svg(
        "Darboğaz haritaları (tek kapı, cep yok): başarı oranı",
        body,
        "Her çubuk 3 senaryo (tohum 11/22/33). Etiket: başarı/payda, ZA = zaman aşımı. Sınır 30 s.",
    )


def time_svg(summary) -> str:
    values = [g["median_planning_time_s_solved"] for g in summary["groups"] if g["median_planning_time_s_solved"]]
    base, top = H - BOTTOM, TOP + 10
    lo = math.floor(math.log10(min(values))) if values else -4
    hi = math.ceil(math.log10(max(values))) if values else 1
    if hi == lo:
        hi += 1

    def y_of(v):
        return base - (math.log10(v) - lo) / (hi - lo) * (base - top)

    ticks = [(y_of(10.0 ** e), f"1e{e}") for e in range(lo, hi + 1)]
    body = _axes("Medyan planlama süresi (s, log)", ticks)
    body += _grouped_bars(
        summary,
        lambda g: g["median_planning_time_s_solved"],
        y_of,
        lambda g: f"n={g['solved']}, ZA {g['timeouts']}",
        "başarı yok",
    )
    body += _legend(W - RIGHT - 140, TOP - 8)
    return _svg(
        "Darboğaz haritaları: başarılı koşuların planlama süresi medyanı",
        body,
        "Yalnızca planlayıcı süresi (stats.runtime_s); tek ölçüm, tek makine. n = başarılı örnek.",
    )


def soc_diff_svg(summary) -> str:
    matched = summary["matched"]
    base, top = H - BOTTOM, TOP + 10
    body = []
    if not matched:
        body += _axes("SoC_PP − SoC_CBS", [])
        body.append(f'<text x="{W / 2}" y="{(TOP + base) / 2}" text-anchor="middle" font-size="14">'
                    "Ortak çözüm yok: karşılaştırılamadı</text>")
    else:
        diffs = [m["soc_diff_pp_minus_cbs"] for m in matched]
        hi = max(max(diffs), 1)
        lo = min(min(diffs), 0)

        def y_of(v):
            return base - (v - lo) / (hi - lo) * (base - top)

        step = max(1, math.ceil((hi - lo) / 5))
        ticks = [(y_of(v), str(v)) for v in range(lo, hi + 1, step)]
        body += _axes("SoC_PP − SoC_CBS (adım)", ticks)
        zero = y_of(0)
        body.append(f'<line x1="{LEFT}" y1="{zero:.2f}" x2="{W - RIGHT}" y2="{zero:.2f}" stroke="#333"/>')
        slot = (W - LEFT - RIGHT) / len(matched)
        for i, m in enumerate(matched):
            cx = LEFT + slot * (i + 0.5)
            d = m["soc_diff_pp_minus_cbs"]
            y = y_of(d)
            if d == 0:
                body.append(f'<circle cx="{cx:.2f}" cy="{zero:.2f}" r="4" fill="#555"/>')
            else:
                y0, h = (y, zero - y) if d > 0 else (zero, y - zero)
                body.append(f'<rect x="{cx - 12:.2f}" y="{y0:.2f}" width="24" height="{h:.2f}" fill="#7a5cc4"/>')
            body.append(f'<text x="{cx:.2f}" y="{min(y, zero) - 4:.2f}" text-anchor="middle" font-size="10">{d}</text>')
            label = f"a{m['agent_count']}-s{m['seed']}"
            body.append(f'<text x="{cx:.2f}" y="{base + 18}" text-anchor="middle" font-size="10">{label}</text>')
    total = len(summary["runs"]) // 2
    return _svg(
        "Darboğaz haritaları: ortak çözümlerde SoC farkı (PP − CBS)",
        body,
        f"Yalnızca iki yöntemin de doğrulanmış çözdüğü senaryolar: {len(matched)}/{total}. Pozitif = PP daha pahalı.",
    )


def build(evidence: Path) -> dict[str, bytes]:
    summary = summarize(load_records(evidence))
    return {
        "sonuclar.md": to_markdown(summary).encode("utf-8"),
        "sonuclar.json": (json.dumps(summary, ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        "basari.svg": success_svg(summary).encode("utf-8"),
        "sure.svg": time_svg(summary).encode("utf-8"),
        "soc-farki.svg": soc_diff_svg(summary).encode("utf-8"),
    }


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("evidence")
    p.add_argument("--out", required=True)
    p.add_argument("--check", action="store_true", help="yazmadan, diskteki çıktılarla bayt bayt karşılaştır")
    args = p.parse_args(argv)
    files = build(Path(args.evidence))
    out = Path(args.out)
    if args.check:
        diff = [n for n, data in files.items() if not (out / n).is_file() or (out / n).read_bytes() != data]
        if diff:
            print(f"Farklı/eksik: {diff}")
            return 1
        print("Analiz çıktıları ham kayıtlardan yeniden üretimle bayt bayt aynı")
        return 0
    out.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (out / name).write_bytes(data)
    print(f"Yazıldı: {', '.join(files)} → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
