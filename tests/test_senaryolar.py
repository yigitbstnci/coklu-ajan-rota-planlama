"""scenarios/ klasöründeki bütün senaryo dosyalarının testleri.

Her dosya:
- okunabilmeli, ``id``'si dosya adıyla aynı olmalı ve V1-V3'ü sağlamalı;
- ``expected`` varsa: referans planı doğrulayıcıdan geçmeli, maliyeti
  ``optimal_soc``'a eşit olmalı ve referans çözücü aynı maliyeti bulmalı
  (yani daha ucuz bir plan yok);
- ``known_unsolvable`` ise: referans çözücü çözüm bulamamalı.

Yeni bir senaryo dosyası eklendiğinde bu testler onu kendiliğinden kapsar.
"""

from pathlib import Path

import pytest
from oracle import solve_optimal

from mapf.core import Agent, Grid, Scenario, check_scenario, load_scenario
from mapf.validate import plan_from_dict, validate

SCENARIOS = sorted((Path(__file__).resolve().parent.parent / "scenarios").glob("*.json"))


def test_senaryo_klasoru_bos_degil():
    names = {p.stem for p in SCENARIOS}
    assert {"S-001", "S-001-K", "S-002-koridor", "S-003-cep"} <= names


@pytest.mark.parametrize("path", SCENARIOS, ids=lambda p: p.stem)
def test_okunur_ve_gecerli(path):
    scen = load_scenario(path)
    assert scen.id == path.stem
    assert check_scenario(scen) == []


@pytest.mark.parametrize("path", SCENARIOS, ids=lambda p: p.stem)
def test_beklenen_sonuc(path):
    scen = load_scenario(path)
    expected = scen.extra.get("expected")

    if scen.known_unsolvable:
        assert expected is None, "Çözümsüz senaryoda beklenen maliyet olamaz"
        assert solve_optimal(scen) is None
        return

    assert expected is not None, "Çözülebilir her senaryo expected.optimal_soc taşımalı"
    report = validate(scen, plan_from_dict(expected["reference_plan"]))
    assert report.valid, [v.to_dict() for v in report.violations]
    assert report.soc == expected["optimal_soc"]

    soc, plan = solve_optimal(scen)
    assert soc == expected["optimal_soc"]
    assert validate(scen, plan).soc == soc


def test_s001k_dogrudan_rotalar_yalnizca_kenar_catismasi():
    scen = load_scenario(SCENARIOS[0].parent / "S-001-K.json")
    plan = {0: [(0, 2), (1, 2), (2, 2), (3, 2)], 1: [(3, 2), (2, 2), (1, 2), (0, 2)]}
    assert [v.kind for v in validate(scen, plan).violations] == ["KENAR_CATISMASI"]


@pytest.mark.parametrize(
    "rows, agents, costs",
    [
        (["."], (Agent(0, (0, 0), (0, 0)),), {0: 0}),
        (["..."], (Agent(0, (0, 0), (0, 0)), Agent(1, (1, 0), (2, 0))), {0: 0, 1: 1}),
        (["...", "#.#"], (Agent(0, (1, 0), (1, 0)), Agent(1, (0, 0), (2, 0))), {0: 2, 1: 2}),
    ],
    ids=["tek-ajan", "diger-ajan-ilerlerken-kalir", "yol-verip-hedefe-doner"],
)
def test_baslangicta_hedefte_olan_ajan(rows, agents, costs):
    scen = Scenario(id="hedefte-baslangic", grid=Grid.from_rows(rows), agents=agents)
    assert check_scenario(scen) == []
    result = solve_optimal(scen)
    assert result is not None
    soc, plan = result
    report = validate(scen, plan)
    assert report.valid
    assert report.costs == costs
    assert soc == report.soc == sum(costs.values())


def test_cep_kaldirilinca_cozumsuz():
    # S-003'ün cebi kapatılırsa S-002 gibi çözümsüz olmalı: cebin işe yaradığının kanıtı.
    scen = load_scenario(SCENARIOS[0].parent / "S-003-cep.json")
    from dataclasses import replace

    closed = replace(scen, grid=Grid.from_rows([".....", "#####"]))
    assert solve_optimal(closed) is None
