"""Bağımsız tohumlu harita aileleri. Harita üretimi ajan sayısını kullanmaz."""
from __future__ import annotations

import heapq

from mapf.core.grid import Grid


def integer(value, low, high, name):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{name}: {low}..{high} aralığında tam sayı bekleniyor")
    return value


def probability(value, name):
    if type(value) not in (int, float) or not 0 <= value <= 1:
        raise ValueError(f"{name}: 0..1 aralığında sayı bekleniyor")
    return value


def grid_of(w, h, walls):
    return Grid.from_rows(["".join("#" if (x, y) in walls else "." for x in range(w)) for y in range(h)])


def random_layout(w, h, rng, opts, ratio, count):
    """Serbest alanı bağlı büyüt. Yüksek clustering engelleri merkezler çevresinde toplar."""
    clustering = probability(opts.pop("clustering", rng.choice([0.0, 0.5, 0.9])), "clustering")
    cells = [(x, y) for y in range(h) for x in range(w)]
    if count >= len(cells):
        raise ValueError("En az bir serbest hücre kalmalı")
    # Rastgele engel öncelikleri, kümeli modda yakın merkezlerden türetilir.
    centers = rng.sample(cells, min(12, len(cells)))
    score = {p: (1 - clustering) * rng.random() + clustering *
             min(abs(p[0]-x) + abs(p[1]-y) for x, y in centers) / max(w, h) for p in cells}
    frontier = []
    seen = set()
    walls = set(cells)

    def add(p):
        if p in walls and p not in seen:
            heapq.heappush(frontier, (-score[p], p))
            seen.add(p)

    add(max(cells, key=score.get))
    while len(walls) > count:
        _, (x, y) = heapq.heappop(frontier)
        walls.remove((x, y))
        for q in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
            add(q)
    return grid_of(w, h, walls), dict(obstacle_ratio=ratio, clustering=clustering)


def warehouse(w, h, rng, opts):
    sw = integer(opts.pop("shelf_width", rng.randint(1, min(4, w-2))), 1, w-2, "shelf_width")
    sh = integer(opts.pop("shelf_height", rng.randint(2, min(8, h-2))), 1, h-2, "shelf_height")
    gap = integer(opts.pop("aisle_width", rng.randint(1, 3)), 1, max(w, h), "aisle_width")

    def starts(size, shelf):
        slack = (size - 2 - shelf) % (shelf + gap)
        return list(range(1 + rng.randint(0, slack), size - shelf, shelf + gap))

    xs, ys = starts(w, sw), starts(h, sh)
    walls = {(x+i, y+j) for x in xs for y in ys for i in range(sw) for j in range(sh)}
    return grid_of(w, h, walls), dict(shelf_width=sw, shelf_height=sh, aisle_width=gap,
                                       shelf_columns=xs, shelf_rows=ys)


def bottleneck(w, h, rng, opts):
    length = integer(opts.pop("corridor_length", rng.randint(1, min(5, w-2))), 1, w-2, "corridor_length")
    margin = min(max(1, w//4), (w-length)//2)
    x = integer(opts.pop("wall_x", rng.randint(margin, w-length-margin)), 1, w-length-1, "wall_x")
    num = integer(opts.pop("door_count", 1), 1, h//2, "door_count")
    if "door_y" in opts:
        if num != 1:
            raise ValueError("door_y yalnız tek kapı içindir")
        doors = [integer(opts.pop("door_y"), 0, h-1, "door_y")]
    else:
        doors = [y+i for i, y in enumerate(sorted(rng.sample(range(h-num+1), num)))]
    walls = {(i, j) for i in range(x, x+length) for j in range(h) if j not in doors}
    return grid_of(w, h, walls), dict(corridor_length=length, wall_x=x, doors=doors, door_count=num)


def maze(w, h, rng, opts):
    """İteratif derinlik öncelikli kazı, isteğe bağlı çıkmaz açma."""
    braid = probability(opts.pop("braid", rng.choice([0, 0.25, 0.5])), "braid")
    nodes = [(x, y) for x in range(0, w, 2) for y in range(0, h, 2)]
    stack = [rng.choice(nodes)]
    opened = set(stack)

    def links(x, y):
        for i, j in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            if 0 <= x+i < w and 0 <= y+j < h:
                yield (x+i, y+j), (x+i//2, y+j//2)

    while stack:
        candidates = [(q, m) for q, m in links(*stack[-1]) if q not in opened]
        if not candidates:
            stack.pop()
            continue
        q, m = rng.choice(candidates)
        opened.update((q, m))
        stack.append(q)
    for p in nodes:
        mids = [m for _, m in links(*p)]
        closed = [m for m in mids if m not in opened]
        if closed and len(mids) - len(closed) == 1 and rng.random() < braid:
            opened.add(rng.choice(closed))
    walls = {(x, y) for x in range(w) for y in range(h)} - opened
    grid = grid_of(w, h, walls)
    return grid, dict(braid=braid, dead_ends=sum(len(grid.neighbors(p)) == 1 for p in grid.free_cells()))


def multi_room(w, h, rng, opts):
    """Dikdörtgenleri ardışık böl. Yeni duvar eski geçitlerin ağzını kapatamaz."""
    n = integer(opts.pop("room_count", rng.randint(2, min(8, max(2, (w+1)//3)))), 2, w*h, "room_count")
    count = integer(opts.pop("connections", 1), 1, min(w, h), "connections")
    rooms = [(0, 0, w, h)]
    walls, doors = set(), []
    for _ in range(n-1):
        candidates = []
        for room in rooms:
            x, y, right, bottom = room
            for vertical in (True, False):
                lo, hi, a, b = (x, right, y, bottom) if vertical else (y, bottom, x, right)
                if b-a <= count:
                    continue
                for cut in range(lo+2, hi-2):
                    ends = [(cut, a-1), (cut, b)] if vertical else [(a-1, cut), (b, cut)]
                    if not any(p in doors for p in ends):
                        candidates.append((room, vertical, cut, a, b))
        if not candidates:
            raise ValueError("Bu bölünmede istenen oda sayısına ulaşılamıyor")
        room, vertical, cut, a, b = rng.choice(candidates)
        rooms.remove(room)
        x, y, right, bottom = room
        if vertical:
            rooms.extend([(x, y, cut, bottom), (cut+1, y, right, bottom)])
        else:
            rooms.extend([(x, y, right, cut), (x, cut+1, right, bottom)])
        line = [(cut, i) if vertical else (i, cut) for i in range(a, b)]
        openings = rng.sample(line, count)
        walls.update(set(line) - set(openings))
        doors.extend(openings)
    return grid_of(w, h, walls), dict(room_count=n, connections=count, doors=doors, rooms=rooms)


BUILDERS = {"warehouse": warehouse, "bottleneck": bottleneck, "maze": maze, "multi_room": multi_room}
