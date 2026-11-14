"""Tek ajanlı ilk çalışan bütün: senaryo -> A* -> bağımsız doğrulama -> gösterim.

Bu akış öncelikli planlamaya (PP) bağımlı değildir; ``test_pp_modulu_yuklenmez``
bunu denetler.
"""

import json
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import pytest

from mapf import __main__ as cli
from mapf.core import Agent, Grid, Scenario, load_scenario, save_scenario, status
from mapf.planners import PLANNERS, PlannerResult, single_agent
from mapf.runner import run_scenario, select_agents
from mapf.search import astar

ROOT = Path(__file__).resolve().parent.parent
S001 = ROOT / "scenarios" / "S-001.json"
SCENARIOS = sorted((ROOT / "scenarios").glob("*.json"))


def scen(name):
    return load_scenario(ROOT / "scenarios" / f"{name}.json")


def tek(name, agent_id=0):
    return select_agents(scen(name), [agent_id])


def bir_ajan(rows, start, goal, known_unsolvable=False):
    return Scenario("test", Grid.from_rows(rows), (Agent(0, start, goal),), known_unsolvable=known_unsolvable)


# ---- PP'den bağımsızlık --------------------------------------------------------


def test_pp_modulu_yuklenmez():
    # Ayrı süreçte: komut satırı çalışır, PP modülü hiç içe aktarılmaz.
    code = (
        "import sys; from mapf import __main__ as cli; "
        f"rc = cli.main([{str(S001)!r}, '--agents', '0']); "
        "assert rc == 0, rc; "
        "assert 'mapf.planners.prioritized' not in sys.modules, 'PP yüklendi'"
    )
    r = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "SoC = 4" in r.stdout


def test_varsayilan_koordinator_tek_ajan():
    assert set(PLANNERS) == {"tek", "pp", "cbs"}
    assert run_scenario(tek("S-001")).planner == "tek"


# ---- 7. hafta tamamlanma ölçütleri ---------------------------------------------


def test_s001_a_ajani_soc_4_makespan_4():
    r = run_scenario(tek("S-001", 0))
    assert r.status == status.COZULDU
    assert r.soc == 4 and r.makespan == 4
    assert r.report.valid
    assert r.planner_result.plan == {0: [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)]}
    assert r.scenario_id == "S-001[A]"


def test_s001_b_ajani_da_cozulur():
    r = run_scenario(tek("S-001", 1))
    assert r.status == status.COZULDU and r.soc == 4 and r.makespan == 4
    assert r.scenario_id == "S-001[B]"


def test_baslangic_hedef_ayni_maliyet_0():
    r = run_scenario(bir_ajan(["..."], (1, 0), (1, 0)))
    assert r.status == status.COZULDU
    assert r.soc == 0 and r.makespan == 0
    assert r.planner_result.plan == {0: [(1, 0)]}


@pytest.mark.parametrize("path", SCENARIOS, ids=lambda p: p.stem)
def test_her_senaryonun_her_ajani_tek_basina_optimal(path):
    # Tek ajanın en iyi maliyeti BFS mesafesidir; doğrulayıcı da aynı maliyeti vermeli.
    s = load_scenario(path)
    for a in s.agents:
        r = run_scenario(select_agents(s, [a.id]))
        assert r.status == status.COZULDU
        assert r.soc == r.makespan == s.grid.bfs_distances(a.start)[a.goal]


@pytest.mark.parametrize("heuristic", ["manhattan", "bfs"])
def test_sezgiseller_ayni_maliyet(heuristic):
    r = run_scenario(tek("S-001"), options={"heuristic": heuristic})
    assert r.status == status.COZULDU and r.soc == 4


def test_sayaclar():
    stats = run_scenario(tek("S-001")).planner_result.stats
    assert stats["low_level_calls"] == 1
    assert stats["low_level_expanded"] >= 4 and stats["low_level_generated"] >= 5
    assert stats["high_level_nodes"] is None  # K-009: yalnızca CBS'de anlamlı
    assert stats["runtime_s"] >= 0


# ---- iki ajanlı girdi reddedilir -----------------------------------------------


def test_iki_ajanli_girdi_uyarlayicida_reddedilir():
    with pytest.raises(ValueError, match="senaryoda 2 ajan var"):
        single_agent.plan(scen("S-001"))


def test_iki_ajanli_girdi_calistiricida_hata_olarak_raporlanir():
    r = run_scenario(scen("S-001"))
    assert r.status == status.HATA
    assert "senaryoda 2 ajan var" in r.error and r.planner_result is None


def test_cli_iki_ajanli_girdi_reddedilir(capsys):
    assert cli.main([str(S001)]) == 2
    captured = capsys.readouterr()
    assert "senaryoda 2 ajan var" in captured.err and "--agents 0" in captured.err
    assert captured.out == ""  # planlayıcı çalıştırılmadı


def test_cli_iki_ajan_secilirse_de_reddedilir(capsys):
    assert cli.main([str(S001), "--agents", "0", "1"]) == 2
    assert "senaryoda 2 ajan var" in capsys.readouterr().err


# ---- nihai durum akışı (G-003 Bölüm 4) -----------------------------------------


def test_zaman_asimi():
    r = run_scenario(tek("S-001"), time_limit_s=0)
    assert r.status == status.ZAMAN_ASIMI and r.soc is None
    assert r.planner_result.info["failed_agent"] == 0


def test_yol_yok_cozum_bulunamadi(monkeypatch):
    # A* ufuk içinde yol bulamazsa COZUM_BULUNAMADI; bu çözümsüzlük kanıtı değildir.
    monkeypatch.setattr(
        single_agent, "space_time_astar", lambda *a, **k: astar.SearchResult(astar.YOL_YOK, None, 3, 4)
    )
    r = run_scenario(tek("S-001"))
    assert r.status == status.COZUM_BULUNAMADI and r.soc is None
    assert r.planner_result.stats["low_level_expanded"] == 3


def test_gecersiz_senaryo_planlayici_calismaz():
    r = run_scenario(bir_ajan([".#."], (0, 0), (2, 0)))  # V3: hedef erişilemez
    assert r.status == status.GECERSIZ_SENARYO and r.planner_result is None
    assert r.scenario_errors and r.scenario_errors[0].startswith("V3")


def test_hatali_plan_gecersiz_cikti(monkeypatch):
    # Planlayıcı "çözdüm" dese de doğrulayıcı reddederse nihai durum GECERSIZ_CIKTI.
    def broken(scenario, time_limit_s, options):
        return PlannerResult(status.COZULDU, {0: [(0, 2), (4, 2)]})

    monkeypatch.setitem(PLANNERS, "bozuk", broken)
    r = run_scenario(tek("S-001"), planner="bozuk")
    assert r.status == status.GECERSIZ_CIKTI and r.soc is None
    assert {v.kind for v in r.report.violations} == {"GECERSIZ_HAREKET"}


def test_istisna_hata(monkeypatch):
    def crash(scenario, time_limit_s, options):
        raise RuntimeError("bilerek")

    monkeypatch.setitem(PLANNERS, "coken", crash)
    r = run_scenario(tek("S-001"), planner="coken")
    assert r.status == status.HATA and "bilerek" in r.error


# ---- K-009: koşu durumu known_unsolvable nedeniyle değişmez -------------------


@pytest.mark.parametrize("limit, expected", [(30, status.COZULDU), (0, status.ZAMAN_ASIMI)])
def test_regresyon_etiket_kosu_durumunu_degistirmez(limit, expected):
    # PR #13 incelemesi: etiketli senaryoda plansız koşu COZUMSUZ'a çevriliyordu.
    s = replace(tek("S-001"), known_unsolvable=True)
    r = run_scenario(s, time_limit_s=limit)
    assert r.status == expected == r.planner_result.status
    assert r.known_unsolvable is True
    d = r.to_dict()
    assert d["status"] == expected and d["known_unsolvable"] is True


def test_regresyon_plansiz_kosuda_cozum_bulunamadi_korunur(monkeypatch):
    monkeypatch.setattr(
        single_agent, "space_time_astar", lambda *a, **k: astar.SearchResult(astar.YOL_YOK, None, 0, 1)
    )
    r = run_scenario(replace(tek("S-001"), known_unsolvable=True))
    assert r.status == status.COZUM_BULUNAMADI and r.known_unsolvable is True


@pytest.mark.parametrize("path", SCENARIOS, ids=lambda p: p.stem)
@pytest.mark.parametrize("limit", [0, 30])
@pytest.mark.parametrize("planner", ["tek", "pp"])
def test_calistirici_hicbir_senaryoda_cozumsuz_uretmez(path, limit, planner):
    s = load_scenario(path)
    if planner == "tek":
        s = select_agents(s, [0])
    for label in (False, True):
        r = run_scenario(replace(s, known_unsolvable=label), planner=planner, time_limit_s=limit)
        assert r.status in {status.COZULDU, status.COZUM_BULUNAMADI, status.ZAMAN_ASIMI}
        assert r.status == r.planner_result.status
        assert r.known_unsolvable is label


def test_ajan_secimi_etiketi_devralmaz():
    s = select_agents(scen("S-002-koridor"), [0])
    assert scen("S-002-koridor").known_unsolvable is True
    assert s.known_unsolvable is False


def test_ajan_secimi_yeniden_numaralandirir():
    s = select_agents(scen("S-001"), [1])
    assert [(a.id, a.name) for a in s.agents] == [(0, "B")]
    with pytest.raises(ValueError):
        select_agents(scen("S-001"), [5])


def test_sonuc_json_serilestirilebilir():
    d = run_scenario(tek("S-001")).to_dict()
    data = json.loads(json.dumps(d))
    assert data["soc"] == 4 and data["makespan"] == 4
    assert data["plan"]["0"][0] == [0, 2]
    assert data["known_unsolvable"] is False
    assert data["stats"]["high_level_nodes"] is None


# ---- komut satırı ---------------------------------------------------------------


def test_cli_tek_ajan(capsys):
    code = cli.main([str(S001), "--agents", "0"])
    out = capsys.readouterr().out
    assert code == 0
    assert "Planlayıcı: tek (sezgisel: manhattan)" in out
    assert "Sonuç: COZULDU" in out and "SoC = 4, makespan = 4" in out
    assert "A***a" in out  # rota haritada çizildi
    assert "öncelik" not in out


def test_cli_json(tmp_path, capsys):
    target = tmp_path / "sonuc.json"
    code = cli.main([str(S001), "--agents", "0", "--heuristic", "bfs", "--json", str(target)])
    assert code == 0 and "SoC = 4" in capsys.readouterr().out
    data = json.loads(target.read_text(encoding="utf-8"))
    assert data["status"] == "COZULDU" and data["planner"] == "tek"


def test_cli_kareler(capsys):
    cli.main([str(S001), "--agents", "0", "--frames"])
    out = capsys.readouterr().out
    assert "t = 0" in out and "t = 4" in out and "t = 5" not in out


def test_cli_bos_ajan_adi_kareleri_bozmaz(tmp_path, capsys):
    scen = tek("S-001")
    path = tmp_path / "bos-ad.json"
    save_scenario(replace(scen, agents=(replace(scen.agents[0], name=""),)), path)
    assert cli.main([str(path), "--frames"]) == 0
    out = capsys.readouterr().out
    assert "SoC = 4, makespan = 4" in out
    assert "0***0" in out and "t = 4" in out


def test_cli_baslangic_hedef_ayni(tmp_path, capsys):
    p = tmp_path / "ayni.json"
    save_scenario(bir_ajan(["..."], (1, 0), (1, 0)), p)
    assert cli.main([str(p)]) == 0
    assert "SoC = 0, makespan = 0" in capsys.readouterr().out


def test_cli_zaman_asimi(capsys):
    code = cli.main([str(S001), "--agents", "0", "--time-limit", "0"])
    out = capsys.readouterr().out
    assert code == 0 and "Sonuç: ZAMAN_ASIMI" in out
    assert "Süre dolduğunda planlanan ajan: A" in out


def test_cli_pp_iki_ajan_json_ve_kareler(tmp_path, capsys):
    target = tmp_path / "pp.json"
    assert cli.main([str(S001), "--planner", "pp", "--priority", "id", "--frames", "--json", str(target)]) == 0
    out = capsys.readouterr().out
    assert "Planlayıcı: pp (sezgisel: manhattan, öncelik: id)" in out
    assert "SoC = 9, makespan = 5" in out
    assert "t = 5" in out and "t = 6" not in out
    data = json.loads(target.read_text(encoding="utf-8"))
    assert data["status"] == status.COZULDU and data["validation"]["valid"]
    assert data["plan"]["1"][1] == data["plan"]["1"][2] == [2, 1]


@pytest.mark.parametrize("limit, expected", [("0", status.ZAMAN_ASIMI), ("30", status.COZUM_BULUNAMADI)])
def test_cli_pp_s002_durum_ve_etiket_ayri(limit, expected, tmp_path, capsys):
    target = tmp_path / "pp.json"
    scenario = ROOT / "scenarios" / "S-002-koridor.json"
    assert cli.main([str(scenario), "--planner", "pp", "--time-limit", limit, "--json", str(target)]) == 0
    out = capsys.readouterr().out
    assert f"Sonuç: {expected}" in out
    assert "Senaryo etiketi: kanıtlı çözümsüz" in out
    data = json.loads(target.read_text(encoding="utf-8"))
    assert data["status"] == data["planner_status"] == expected
    assert data["known_unsolvable"] is True
    assert data["soc"] is data["makespan"] is None


def test_cli_tek_ajan_pp_onceligini_reddeder(capsys):
    with pytest.raises(SystemExit) as error:
        cli.main([str(S001), "--agents", "0", "--priority", "id"])
    assert error.value.code == 2
    assert "--priority yalnızca --planner pp" in capsys.readouterr().err


def test_cli_etiket_ayri_satirda(tmp_path, capsys):
    p = tmp_path / "etiketli.json"
    save_scenario(replace(tek("S-001"), known_unsolvable=True), p)
    code = cli.main([str(p), "--time-limit", "0"])
    out = capsys.readouterr().out
    assert code == 0 and "Sonuç: ZAMAN_ASIMI" in out
    assert "Senaryo etiketi: kanıtlı çözümsüz (known_unsolvable)" in out
    assert "COZUMSUZ" not in out


def test_cli_etiketsiz_senaryoda_etiket_satiri_yok(capsys):
    cli.main([str(S001), "--agents", "0"])
    assert "Senaryo etiketi" not in capsys.readouterr().out


def test_cli_dosya_yok(capsys):
    assert cli.main(["yok.json"]) == 2
    assert "Dosya bulunamadı" in capsys.readouterr().err


def test_cli_olmayan_ajan(capsys):
    assert cli.main([str(S001), "--agents", "5"]) == 2
    assert "Senaryoda olmayan ajan" in capsys.readouterr().err


def test_cli_bozuk_json(tmp_path, capsys):
    p = tmp_path / "bozuk.json"
    p.write_text('{"id": "x", "known_unsolvable": "false"}', encoding="utf-8")
    assert cli.main([str(p)]) == 2
    assert "Senaryo okunamadı" in capsys.readouterr().err


def test_cli_gecersiz_senaryo_cikis_1(tmp_path, capsys):
    p = tmp_path / "bad.json"
    save_scenario(bir_ajan([".#."], (0, 0), (2, 0)), p)
    assert cli.main([str(p)]) == 1
    out = capsys.readouterr().out
    assert "GECERSIZ_SENARYO" in out and "V3" in out
