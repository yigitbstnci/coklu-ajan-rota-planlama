"""Küçük senaryolar için kesin (optimal) referans çözücü. YALNIZCA TEST İÇİNDİR.

Bütün ajanları birlikte, ortak durum uzayında Dijkstra ile arar. Durum sayısı
ajan sayısıyla üstel büyür; yalnızca birkaç ajanlı küçük haritalarda kullanılır.
Amaç, elle kurulan senaryoların optimal toplam maliyetini (SoC) kanıtlamak ve
ileride CBS'nin sonucunu karşılaştırmaktır.

Kurallar doğrulayıcıyla aynıdır (G-002): bekle + 4 yön; düğüm ve kenar
çatışması yasak; takip serbest; ajan hedefte kalır ama yol vermek için
ayrılabilir.

Maliyet modeli (R9): Her ajanın "kalıcı vardı" bayrağı vardır. Ajan hedefteyken
bayrağı açabilir; açıldıktan sonra hedefte beklemek zorundadır. Başlangıçta
hedefte olan ajan t=0'da bayrağını açabilir veya kapalı tutup daha sonra
yol verebilir. Her adımda bayrağı kapalı ajan sayısı kadar
maliyet eklenir. Böylece C_i kalıcı varış zamanına eşit olur.

Durum uzayı tükenirse senaryo kanıtlı olarak çözümsüzdür. Durum sınırı
aşılırsa arama hata verir ve çözümsüzlük sonucu üretmez.
"""

from __future__ import annotations

import heapq
import itertools

from mapf.core import MOVES, Scenario

MAX_STATES = 2_000_000


def solve_optimal(scenario: Scenario) -> tuple[int, dict[int, list[tuple[int, int]]]] | None:
    """(SoC, plan) döndürür. Arama uzayı tükenirse None döndürür."""
    grid = scenario.grid
    agents = sorted(scenario.agents, key=lambda a: a.id)
    goals = tuple(a.goal for a in agents)
    k = len(agents)

    start_positions = tuple(a.start for a in agents)
    initial_flags = [(False, True) if a.start == a.goal else (False,) for a in agents]
    dist = {(start_positions, flags): 0 for flags in itertools.product(*initial_flags)}
    parent = dict.fromkeys(dist)
    tie = itertools.count()
    heap = [(0, next(tie), state) for state in dist]

    while heap:
        cost, _, state = heapq.heappop(heap)
        if cost > dist[state]:
            continue
        positions, flags = state
        if all(flags):
            return cost, _build_plan(parent, state, agents)
        if len(dist) > MAX_STATES:
            raise RuntimeError("Senaryo referans çözücü için çok büyük")

        step_cost = sum(1 for f in flags if not f)
        options = []
        for i in range(k):
            pos = positions[i]
            if flags[i]:
                options.append([(pos, True)])
                continue
            moves = []
            for dx, dy in MOVES:
                nxt = (pos[0] + dx, pos[1] + dy)
                if grid.is_free(nxt):
                    moves.append((nxt, False))
                    if nxt == goals[i]:
                        moves.append((nxt, True))
            options.append(moves)

        for combo in itertools.product(*options):
            new_pos = tuple(c[0] for c in combo)
            if len(set(new_pos)) < k:
                continue  # düğüm çatışması
            if any(
                new_pos[i] == positions[j] and new_pos[j] == positions[i] and positions[i] != new_pos[i]
                for i in range(k)
                for j in range(i + 1, k)
            ):
                continue  # kenar çatışması
            new_state = (new_pos, tuple(c[1] for c in combo))
            new_cost = cost + step_cost
            if new_cost < dist.get(new_state, float("inf")):
                dist[new_state] = new_cost
                parent[new_state] = state
                heapq.heappush(heap, (new_cost, next(tie), new_state))
    return None


def _build_plan(parent, state, agents):
    states = []
    while state is not None:
        states.append(state)
        state = parent[state]
    states.reverse()
    # Her ajanın konum dizisinden kalıcı varış sonrası hedef beklemelerini kırp.
    plan = {}
    for idx, agent in enumerate(agents):
        path = [s[0][idx] for s in states]
        while len(path) > 1 and path[-1] == agent.goal and path[-2] == agent.goal:
            path.pop()
        plan[agent.id] = path
    return plan
