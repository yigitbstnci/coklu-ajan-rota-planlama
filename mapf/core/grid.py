"""Izgara harita modeli.

Sözleşme (G-003 Bölüm 1, G-002 R1 ve R3):
- Hücre ``(x, y)``: sol üst ``(0, 0)``, x sağa, y aşağı artar.
- Satır listesinde erişim ``rows[y][x]``; önce satır (y), sonra sütun (x).
- ``#`` engel, ``.`` serbest hücre. Harita dışı her hücre engel gibi davranır.
- Eylemler: bekle, yukarı, aşağı, sol, sağ. Çapraz hareket yoktur.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from typing import Iterator, Mapping

Cell = tuple[int, int]

FREE = "."
OBSTACLE = "#"

# (dx, dy). Sıra: bekle, yukarı, aşağı, sol, sağ. Yukarı y'yi azaltır.
MOVES: tuple[Cell, ...] = ((0, 0), (0, -1), (0, 1), (-1, 0), (1, 0))


class GridFormatError(ValueError):
    """Harita satırları sözleşmeye uymuyor."""


@dataclass(frozen=True)
class Grid:
    """Değiştirilemez ızgara harita. ``rows[y][x]`` ile okunur."""

    width: int
    height: int
    rows: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise GridFormatError(f"Boyut pozitif olmalı: width={self.width}, height={self.height}")
        if len(self.rows) != self.height:
            raise GridFormatError(f"Satır sayısı {len(self.rows)}, height={self.height} bekleniyordu")
        for y, row in enumerate(self.rows):
            if len(row) != self.width:
                raise GridFormatError(f"{y}. satırın uzunluğu {len(row)}, width={self.width} bekleniyordu")
            bad = set(row) - {FREE, OBSTACLE}
            if bad:
                raise GridFormatError(f"{y}. satırda geçersiz karakter: {sorted(bad)}")

    @classmethod
    def from_rows(cls, rows: list[str] | tuple[str, ...]) -> Grid:
        """Satırlardan harita kurar; boyutu satırlardan çıkarır."""
        rows = tuple(rows)
        if not rows:
            raise GridFormatError("Harita en az bir satır içermeli")
        return cls(width=len(rows[0]), height=len(rows), rows=rows)

    def in_bounds(self, cell: Cell) -> bool:
        x, y = cell
        return 0 <= x < self.width and 0 <= y < self.height

    def is_free(self, cell: Cell) -> bool:
        """Harita içinde ve engel değilse True."""
        return self.in_bounds(cell) and self.rows[cell[1]][cell[0]] == FREE

    def neighbors(self, cell: Cell) -> list[Cell]:
        """Bekleme hariç, gidilebilen 4-komşular (MOVES sırasıyla)."""
        x, y = cell
        result = []
        for dx, dy in MOVES[1:]:
            nxt = (x + dx, y + dy)
            if self.is_free(nxt):
                result.append(nxt)
        return result

    def free_cells(self) -> Iterator[Cell]:
        """Serbest hücreleri satır satır (y, sonra x) verir."""
        for y, row in enumerate(self.rows):
            for x, ch in enumerate(row):
                if ch == FREE:
                    yield (x, y)

    def num_free(self) -> int:
        return sum(row.count(FREE) for row in self.rows)

    def bfs_distances(self, source: Cell) -> dict[Cell, int]:
        """Diğer ajanlar yokken ``source``'tan her erişilebilir hücreye en kısa adım sayısı.

        Harita yönsüz olduğu için hedef-mesafe tablosu olarak da kullanılabilir
        (G-003: ``bfs_distance`` sezgiseli).
        """
        if not self.is_free(source):
            return {}
        dist = {source: 0}
        queue = deque([source])
        while queue:
            cell = queue.popleft()
            for nxt in self.neighbors(cell):
                if nxt not in dist:
                    dist[nxt] = dist[cell] + 1
                    queue.append(nxt)
        return dist

    def render(self, marks: Mapping[Cell, str] | None = None) -> str:
        """Haritayı metin olarak çizer; ``marks`` ile hücrelere tek karakter yazılır."""
        marks = marks or {}
        lines = []
        for y, row in enumerate(self.rows):
            lines.append("".join(marks.get((x, y), ch) for x, ch in enumerate(row)))
        return "\n".join(lines)
