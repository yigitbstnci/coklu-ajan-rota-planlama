"""Yeniden üretilen 15 geometri ve çapraz yerleşim örnekleri için SVG."""
from mapf.generation import generate_scenario

FAMILIES = {"random": "Rastgele", "warehouse": "Depo", "bottleneck": "Darboğaz",
            "maze": "Labirent", "multi_room": "Çok odalı"}


def panel(s, x, y):
    print(f'<g transform="translate({x} {y})">')
    print('<rect width="224" height="224" fill="#edf2f7" stroke="#9daebe"/>')
    walls = "".join(f"M{i*7} {j*7}h7v7h-7Z" for j, row in enumerate(s.grid.rows)
                    for i, value in enumerate(row) if value == "#")
    print(f'<path d="{walls}" fill="#263955"/>')
    for a in s.agents:
        u, v = a.start
        i, j = a.goal
        print(f'<circle cx="{u*7+3.5}" cy="{v*7+3.5}" r="3.3" fill="#007d70"/>')
        print(f'<rect x="{i*7+.5}" y="{j*7+.5}" width="6" height="6" fill="#db5007"/>')
    print('</g>')


def label(x, y, message, size=18):
    print(f'<text x="{x}" y="{y}" font-size="{size}">{message}</text>')


def main():
    print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1670" viewBox="0 0 900 1670">')
    print('<title>İki bağımsız tohumla üretilen harita ve yerleşimler</title>')
    print('<rect width="900" height="1670" fill="white"/>')
    print('<g font-family="Arial,sans-serif" fill="#172b45">')
    label(22, 38, "Harita değişirken ajan tohumu sabit (101)", 27)
    label(22, 70, "32 × 32 hücre   /   12 ajan   /   Yeşil daire başlangıç, turuncu kare hedef", 17)
    for col, seed in enumerate((42, 43, 44)):
        label(184+col*245, 110, f"Harita tohumu {seed}")
        for row, (kind, title) in enumerate(FAMILIES.items()):
            if col == 0:
                label(21, 238+row*240, title)
            panel(generate_scenario(kind, 12, map_seed=seed, agent_seed=101), 155+col*245, 125+row*240)
    label(22, 1360, "Ajanlar değişirken depo haritası sabit (43)", 25)
    for col, seed in enumerate((101, 102, 103)):
        label(184+col*245, 1398, f"Ajan tohumu {seed}")
        panel(generate_scenario("warehouse", 12, map_seed=43, agent_seed=seed), 155+col*245, 1415)
    print('</g></svg>')


if __name__ == "__main__":
    main()
