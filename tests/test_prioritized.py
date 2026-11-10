from dataclasses import replace
from pathlib import Path

import pytest
from oracle import solve_optimal

from mapf.core import Agent, Grid, Scenario, check_scenario, load_scenario, status
from mapf.planners import prioritized
from mapf.validate import validate

ROOT = Path(__file__).resolve().parent.parent


def scen(name):
    return load_scenario(ROOT / "scenarios" / f"{name}.json")


@pytest.mark.parametrize("priority", ["id", "longest_first", [1, 0]])
@pytest.mark.parametrize("heuristic", ["manhattan", "bfs"])
def test_s001_optimal_cozum(priority, heuristic):
    s = scen("S-001")
    res = prioritized.plan(s, options={"priority": priority, "heuristic": heuristic})
    assert res.status == status.COZULDU
    report = validate(s, res.plan)
    assert report.valid and report.soc == 9 and report.makespan == 5
    assert res.stats["low_level_calls"] == 2
    assert res.stats["high_level_nodes"] is None  # K-009: PP için uygulanamaz


def test_s001k_b_yol_verir():
    s = scen("S-001-K")
    res = prioritized.plan(s)
    report = validate(s, res.plan)
    assert report.valid and report.soc == 8  # optimal (referans çözücü de 8 buluyor)


@pytest.mark.parametrize("priority", [[0, 1], [1, 0]])
def test_s003_cep_pp_sira_yuzunden_basarisiz(priority):
    # Çözüm var (referans çözücü: SoC 11), ama hangi sırayla olursa olsun önce
    # planlanan ajan doğrudan gidip karşı tarafın başlangıcına park ediyor;
    # ikinci ajan cebe zamanında giremiyor. PP'nin eksikliğinin somut örneği.
    s = scen("S-003-cep")
    # Senaryo çözülebilir ve çözümsüz olarak etiketlenmemiş: başarısızlık PP'nin
    # sırasından kaynaklanıyor, senaryodan değil.
    assert check_scenario(s) == []
    assert s.known_unsolvable is False
    assert solve_optimal(s)[0] == 11
    res = prioritized.plan(s, options={"priority": priority})
    assert res.status == status.COZUM_BULUNAMADI
    assert res.status != status.COZUMSUZ
    assert res.plan is None
    assert res.info["failed_agent"] == priority[1]


def test_koridor_etiketi_pp_sonucunu_degistirmez():
    # S-002 kanıtlı çözümsüz (known_unsolvable: true). PP bu etikete bakmaz;
    # sonucu yine COZUM_BULUNAMADI'dir. Etiket raporda ayrıca verilir (#14).
    s = scen("S-002-koridor")
    assert s.known_unsolvable is True
    assert solve_optimal(s) is None
    res = prioritized.plan(s)
    assert res.status == status.COZUM_BULUNAMADI
    assert res.plan is None


def test_etiket_degisse_de_pp_sonucu_ayni():
    # Aynı S-003 haritası known_unsolvable=True ile işaretlense bile PP aynı
    # sonucu verir: PP'nin sonucu etiketten bağımsızdır.
    s = scen("S-003-cep")
    marked = replace(s, known_unsolvable=True)
    a = prioritized.plan(s)
    b = prioritized.plan(marked)
    assert a.status == b.status == status.COZUM_BULUNAMADI
    assert a.info["failed_agent"] == b.info["failed_agent"]


SCENARIO_FILES = sorted((ROOT / "scenarios").glob("*.json"))


@pytest.mark.parametrize("path", SCENARIO_FILES, ids=lambda p: p.stem)
@pytest.mark.parametrize("priority", ["id", "longest_first"])
def test_tum_senaryolarda_pp_sonucu_gecerli(path, priority):
    # Her senaryo dosyasında: PP asla COZUMSUZ demez; çözdüyse plan bağımsız
    # doğrulayıcıdan geçer ve maliyeti referans optimumdan küçük olamaz.
    s = load_scenario(path)
    res = prioritized.plan(s, options={"priority": priority})
    assert res.status in {status.COZULDU, status.COZUM_BULUNAMADI, status.ZAMAN_ASIMI}
    if res.status == status.COZULDU:
        report = validate(s, res.plan)
        assert report.valid, [v.to_dict() for v in report.violations]
        expected = s.extra.get("expected")
        if expected:
            assert report.soc >= expected["optimal_soc"]
    else:
        assert res.plan is None


def test_sure_siniri_asilirsa_zaman_asimi():
    res = prioritized.plan(scen("S-001"), time_limit_s=-1)
    assert res.status == status.ZAMAN_ASIMI and res.plan is None


def test_uzun_yol_once_sirasi():
    g = Grid.from_rows(["......"])
    s = Scenario("t", g, (Agent(0, (0, 0), (1, 0)), Agent(1, (2, 0), (5, 0)), Agent(2, (3, 0), (4, 0))))
    # Mesafeler: 0 -> 1, 1 -> 3, 2 -> 1; eşitlikte kimlik sırası.
    assert prioritized.priority_order(s, "longest_first") == [1, 0, 2]


def test_gecersiz_oncelik_listesi():
    with pytest.raises(ValueError):
        prioritized.priority_order(scen("S-001"), [0, 0])
    with pytest.raises(ValueError):
        prioritized.priority_order(scen("S-001"), "rastgele")


def test_dort_ajan_kavsak_gecerli_plan():
    # S-001 haritasında dört ajan, dördü de merkezden geçiyor.
    g = scen("S-001").grid
    agents = (
        Agent(0, (0, 2), (4, 2)), Agent(1, (2, 0), (2, 4)),
        Agent(2, (4, 2), (0, 2)), Agent(3, (2, 4), (2, 0)),
    )
    s = Scenario("dortlu", g, agents)
    res = prioritized.plan(s)
    assert res.status == status.COZULDU
    report = validate(s, res.plan)
    assert report.valid
    assert report.soc >= 4 * 4  # her ajanın tek başına en kısa yolu 4
