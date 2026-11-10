import json
from dataclasses import replace
from pathlib import Path

import pytest

from mapf import __main__ as cli
from mapf.core import Agent, Grid, Scenario, load_scenario, status
from mapf.planners import PLANNERS, PlannerResult
from mapf.runner import run_scenario, select_agents

ROOT = Path(__file__).resolve().parent.parent
S001 = ROOT / "scenarios" / "S-001.json"


def scen(name):
    return load_scenario(ROOT / "scenarios" / f"{name}.json")


# ---- nihai durum akışı (G-003 Bölüm 4) -----------------------------------------


def test_cozuldu():
    r = run_scenario(scen("S-001"))
    assert r.status == status.COZULDU and r.soc == 9 and r.makespan == 5


def test_tek_ajan_yedinci_hafta_hedefi():
    r = run_scenario(select_agents(scen("S-001"), [0]))
    assert r.status == status.COZULDU and r.soc == 4
    assert r.scenario_id == "S-001[A]"


def test_cozum_bulunamadi_maliyet_yok():
    r = run_scenario(scen("S-003-cep"))
    assert r.status == status.COZUM_BULUNAMADI and r.soc is None


def test_bilinen_cozumsuz_senaryoda_koşu_durumu_korunur():
    # K-009: kanıtlı çözümsüzlük senaryo bilgisidir; koşunun durumu değiştirilmez.
    r = run_scenario(scen("S-002-koridor"))
    assert r.status == status.COZUM_BULUNAMADI
    assert r.planner_result.status == status.COZUM_BULUNAMADI
    assert r.known_unsolvable is True
    assert r.soc is None and r.makespan is None


def test_regresyon_s002_zaman_asimi_korunur():
    # İnceleme bulgusu (PR #13): S-002, time_limit_s=0 ile planlayıcıda ZAMAN_ASIMI
    # iken çalıştırıcı COZUMSUZ raporluyordu. Zaman aşımı aynen korunmalı.
    r = run_scenario(scen("S-002-koridor"), time_limit_s=0)
    assert r.planner_result.status == status.ZAMAN_ASIMI
    assert r.status == status.ZAMAN_ASIMI
    assert r.known_unsolvable is True
    d = r.to_dict()
    assert d["status"] == "ZAMAN_ASIMI" and d["known_unsolvable"] is True
    assert d["soc"] is None and d["makespan"] is None


@pytest.mark.parametrize("path", sorted((ROOT / "scenarios").glob("*.json")), ids=lambda p: p.stem)
@pytest.mark.parametrize("limit", [0, 30])
def test_calistirici_hicbir_senaryoda_cozumsuz_uretmez(path, limit):
    s = load_scenario(path)
    r = run_scenario(s, time_limit_s=limit)
    assert r.status != status.COZUMSUZ
    assert r.known_unsolvable is s.known_unsolvable
    assert r.to_dict()["known_unsolvable"] is s.known_unsolvable
    if r.planner_result is not None and r.planner_result.plan is None:
        assert r.status == r.planner_result.status  # plansız koşuda durum aynen korunur


def test_gecersiz_senaryo_planlayici_calismaz():
    s = scen("S-001")
    bad = replace(s, agents=(s.agents[0], replace(s.agents[1], goal=s.agents[0].goal)))
    r = run_scenario(bad)
    assert r.status == status.GECERSIZ_SENARYO and r.planner_result is None
    assert r.scenario_errors and r.scenario_errors[0].startswith("V2")


def test_zaman_asimi():
    assert run_scenario(scen("S-001"), time_limit_s=-1).status == status.ZAMAN_ASIMI


def test_hatali_plan_gecersiz_cikti(monkeypatch):
    # Planlayıcı "çözdüm" dese de doğrulayıcı reddederse nihai durum GECERSIZ_CIKTI.
    def broken(scenario, time_limit_s, options):
        return PlannerResult(status.COZULDU, {0: [(0, 2), (4, 2)], 1: [(2, 0), (2, 4)]})

    monkeypatch.setitem(PLANNERS, "bozuk", broken)
    r = run_scenario(scen("S-001"), planner="bozuk")
    assert r.status == status.GECERSIZ_CIKTI and r.soc is None
    assert {v.kind for v in r.report.violations} == {"GECERSIZ_HAREKET"}


def test_istisna_hata(monkeypatch):
    def crash(scenario, time_limit_s, options):
        raise RuntimeError("bilerek")

    monkeypatch.setitem(PLANNERS, "coken", crash)
    r = run_scenario(scen("S-001"), planner="coken")
    assert r.status == status.HATA and "bilerek" in r.error


def test_ajan_secimi_yeniden_numaralandirir():
    s = select_agents(scen("S-001"), [1])
    assert [(a.id, a.name) for a in s.agents] == [(0, "B")]
    with pytest.raises(ValueError):
        select_agents(scen("S-001"), [5])


def test_sonuc_json_serilestirilebilir():
    d = run_scenario(scen("S-001")).to_dict()
    assert json.loads(json.dumps(d))["soc"] == 9
    assert d["plan"]["0"][0] == [0, 2]


# ---- komut satırı ---------------------------------------------------------------


def test_cli_tek_ajan(capsys):
    code = cli.main([str(S001), "--agents", "0"])
    out = capsys.readouterr().out
    assert code == 0
    assert "Sonuç: COZULDU" in out and "SoC = 4" in out
    assert "A***a" in out  # rota haritada çizildi


def test_cli_iki_ajan_ve_json(tmp_path, capsys):
    target = tmp_path / "sonuc.json"
    code = cli.main([str(S001), "--heuristic", "bfs", "--json", str(target)])
    assert code == 0 and "SoC = 9" in capsys.readouterr().out
    assert json.loads(target.read_text(encoding="utf-8"))["status"] == "COZULDU"


def test_cli_kareler(capsys):
    cli.main([str(S001), "--frames"])
    out = capsys.readouterr().out
    assert "t = 0" in out and "t = 5" in out


def test_cli_cozum_bulunamadi_cikis_0(capsys):
    code = cli.main([str(ROOT / "scenarios" / "S-003-cep.json")])
    assert code == 0 and "Yol bulunamayan ajan: B" in capsys.readouterr().out


def test_cli_bilinen_cozumsuz_etiket_ayri_satirda(capsys):
    code = cli.main([str(ROOT / "scenarios" / "S-002-koridor.json")])
    out = capsys.readouterr().out
    assert code == 0
    assert "Sonuç: COZUM_BULUNAMADI" in out
    assert "Senaryo etiketi: kanıtlı çözümsüz (known_unsolvable)" in out
    assert "COZUMSUZ" not in out


def test_cli_bilinen_cozumsuz_zaman_asimi(capsys, tmp_path):
    target = tmp_path / "s002.json"
    code = cli.main([str(ROOT / "scenarios" / "S-002-koridor.json"), "--time-limit", "0", "--json", str(target)])
    out = capsys.readouterr().out
    assert code == 0 and "Sonuç: ZAMAN_ASIMI" in out
    assert "Süre dolduğunda planlanan ajan: A" in out and "Yol bulunamayan" not in out
    data = json.loads(target.read_text(encoding="utf-8"))
    assert data["status"] == "ZAMAN_ASIMI" and data["known_unsolvable"] is True


def test_cli_cozulebilir_senaryoda_etiket_satiri_yok(capsys):
    cli.main([str(S001)])
    assert "Senaryo etiketi" not in capsys.readouterr().out


def test_cli_dosya_yok(capsys):
    assert cli.main(["yok.json"]) == 2


def test_cli_gecersiz_senaryo_cikis_1(tmp_path, capsys):
    s = Scenario("bad", Grid.from_rows(["..."]), (Agent(0, (0, 0), (2, 0)), Agent(1, (1, 0), (2, 0))))
    from mapf.core import save_scenario

    p = tmp_path / "bad.json"
    save_scenario(s, p)
    assert cli.main([str(p)]) == 1
    assert "GECERSIZ_SENARYO" in capsys.readouterr().out
