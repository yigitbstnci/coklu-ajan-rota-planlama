"""G-005'e uygun özetler: başarı oranı ve eşleşmiş maliyet karşılaştırması.

- Başarı oranı = COZULDU ÷ geçerli girdili koşular. Payda: COZULDU, COZUM_BULUNAMADI,
  ZAMAN_ASIMI, GECERSIZ_CIKTI, HATA. GECERSIZ_SENARYO paydaya girmez, ayrı sayılır.
- Maliyet karşılaştırması yalnızca seçilen yöntemlerin hepsinin COZULDU verdiği aynı
  senaryolarda yapılır.

Girdi, ``summary.csv`` satırları (metin) veya aynı anahtarlı sözlüklerdir.
"""

from __future__ import annotations

from collections import Counter
from typing import Any, Iterable, Mapping

from mapf.core import status


def _int_or_none(value: Any) -> int | None:
    if value is None or value == "":
        return None
    return int(value)


def success_rates(rows: Iterable[Mapping[str, Any]]) -> dict[tuple[str, str], dict[str, Any]]:
    """``(grup, yöntem)`` başına başarı sayıları ve oranı."""
    counts: dict[tuple[str, str], Counter] = {}
    for row in rows:
        counts.setdefault((row["group"], row["method"]), Counter())[row["status"]] += 1
    result = {}
    for key, c in sorted(counts.items()):
        denominator = sum(n for s, n in c.items() if s != status.GECERSIZ_SENARYO)
        solved = c[status.COZULDU]
        result[key] = {
            "solved": solved,
            "denominator": denominator,
            "rate": solved / denominator if denominator else None,
            "invalid_input": c[status.GECERSIZ_SENARYO],
            "statuses": {s: c[s] for s in status.ALL if c[s]},
        }
    return result


def matched_costs(rows: Iterable[Mapping[str, Any]], methods: tuple[str, ...] = ("pp", "cbs")) -> list[dict[str, Any]]:
    """Tüm ``methods`` yöntemlerinin çözdüğü senaryolar için SoC ve makespan (en az iki yöntem)."""
    if len(methods) < 2:
        raise ValueError("Eşleşmiş karşılaştırma için en az iki yöntem gerekir")
    by_scenario: dict[tuple[str, str], dict[str, Mapping[str, Any]]] = {}
    for row in rows:
        by_scenario.setdefault((row["group"], row["scenario_id"]), {})[row["method"]] = row
    matched = []
    for (group, sid), per_method in sorted(by_scenario.items()):
        if all(m in per_method and per_method[m]["status"] == status.COZULDU for m in methods):
            matched.append(
                {
                    "group": group,
                    "scenario_id": sid,
                    "soc": {m: _int_or_none(per_method[m]["soc"]) for m in methods},
                    "makespan": {m: _int_or_none(per_method[m]["makespan"]) for m in methods},
                }
            )
    return matched


def format_summary(rows: list[Mapping[str, Any]], methods: tuple[str, ...] = ("pp", "cbs")) -> str:
    lines = ["Başarı (COZULDU / geçerli girdili koşu; GECERSIZ_SENARYO ayrı):"]
    for (group, method), s in success_rates(rows).items():
        rate = "-" if s["rate"] is None else f"{s['rate']:.2f}"
        lines.append(
            f"  {group:5} {method:4} {s['solved']}/{s['denominator']} = {rate}  "
            f"geçersiz girdi {s['invalid_input']}  {s['statuses']}"
        )
    present = {r["method"] for r in rows}
    if len(methods) >= 2 and all(m in present for m in methods):
        matched = matched_costs(rows, methods)
        lines.append(f"İki yöntemin de çözdüğü eşleşmiş senaryo: {len(matched)}")
    else:
        lines.append("Eşleşmiş maliyet karşılaştırması yok: en az iki yöntemin birlikte koşulması gerekir")
    return "\n".join(lines)
