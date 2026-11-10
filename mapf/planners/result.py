"""Koordinatörlerin ortak sonuç biçimi (G-003 Bölüm 3)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from mapf.core.grid import Cell


@dataclass
class PlannerResult:
    """Bir koordinatörün çıktısı.

    ``status``: COZULDU, COZUM_BULUNAMADI veya ZAMAN_ASIMI. COZULDU bir İDDİADIR;
    nihai durumu çalıştırıcı, bağımsız doğrulayıcının sonucuna göre verir.

    ``stats`` sayaçları:
    - ``runtime_s``: yalnızca planlama süresi (senaryo okuma ve doğrulama hariç).
    - ``low_level_expanded`` / ``low_level_generated``: bütün A* çağrılarının toplamı.
    - ``low_level_calls``: A* çağrı sayısı.
    - ``high_level_nodes``: çatışmayı çözmek için dallandırılan kısıt ağacı düğümü
      (CBS; çatışmasız son düğüm ve yalnızca üretilenler sayılmaz). PP için
      uygulanamaz: ``None`` (K-009, G-005).
    """

    status: str
    plan: dict[int, list[Cell]] | None
    stats: dict[str, Any] = field(default_factory=dict)
    info: dict[str, Any] = field(default_factory=dict)
