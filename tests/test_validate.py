"""Doğrulayıcı testleri. Örnekler G-002 Bölüm 2-6 ve G-003 Bölüm 5'ten."""

import json
from pathlib import Path

import pytest

from mapf.core import Agent, Grid, Scenario, load_scenario
from mapf.validate import (
    BILINMEYEN_AJAN,
    DUGUM_CATISMASI,
    EKSIK_AJAN,
    ENGEL,
    GECERSIZ_HAREKET,
    GECERSIZ_PLAN_BICIMI,
    KENAR_CATISMASI,
    SINIR_DISI,
    YANLIS_BASLANGIC,
    YANLIS_HEDEF,
    load_plan,
    plan_from_dict,
    plan_to_dict,
    validate,
)

ROOT = Path(__file__).resolve().parent.parent
S001_ROWS = (".....", ".#.#.", ".....", ".#.#.", ".....")


@pytest.fixture
def s001():
    return load_scenario(ROOT / "scenarios" / "S-001.json")


@pytest.fixture
def s001k():
    return make([Agent(0, (0, 2), (3, 2), "A"), Agent(1, (3, 2), (0, 2), "B")])


def make(agents, rows=S001_ROWS):
    return Scenario(id="test", grid=Grid.from_rows(rows), agents=tuple(agents))


def kinds(report):
    return [v.kind for v in report.violations]


# ---- G-003 Bölüm 5: belgedeki örnekler birebir ------------------------------


def test_s001_gecerli_plan_soc_9_makespan_5(s001):
    plan = plan_from_dict({
        "0": [[0, 2], [0, 2], [1, 2], [2, 2], [3, 2], [4, 2]],
        "1": [[2, 0], [2, 1], [2, 2], [2, 3], [2, 4]],
    })
    report = validate(s001, plan)
    assert report.to_dict() == {"valid": True, "violations": [], "soc": 9, "makespan": 5}
    assert report.costs == {0: 5, 1: 4}


def test_s001_dogrudan_rotalar_dugum_catismasi(s001):
    plan = plan_from_dict({
        "0": [[0, 2], [1, 2], [2, 2], [3, 2], [4, 2]],
        "1": [[2, 0], [2, 1], [2, 2], [2, 3], [2, 4]],
    })
    assert validate(s001, plan).to_dict() == {
        "valid": False, "soc": None, "makespan": None,
        "violations": [{"kind": "DUGUM_CATISMASI", "a1": 0, "a2": 1, "cell": [2, 2], "t": 2}],
    }


def test_s001k_kenar_catismasi_dugum_catismasi_yok(s001k):
    plan = plan_from_dict({
        "0": [[0, 2], [1, 2], [2, 2], [3, 2]],
        "1": [[3, 2], [2, 2], [1, 2], [0, 2]],
    })
    assert validate(s001k, plan).to_dict() == {
        "valid": False, "soc": None, "makespan": None,
        "violations": [{"kind": "KENAR_CATISMASI", "a1": 0, "a2": 1, "from": [1, 2], "to": [2, 2], "t": 1}],
    }


def test_s001k_yan_gecit_gecerli(s001k):
    plan = {
        0: [(0, 2), (1, 2), (2, 2), (3, 2)],
        1: [(3, 2), (2, 2), (2, 1), (2, 2), (1, 2), (0, 2)],
    }
    assert validate(s001k, plan).to_dict() == {
        "valid": True, "violations": [], "soc": 8, "makespan": 5,
    }


def test_simetrik_cozum_b_bekler(s001):
    plan = {
        0: [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)],
        1: [(2, 0), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4)],
    }
    report = validate(s001, plan)
    assert report.valid and report.soc == 9 and report.makespan == 5


# ---- hedefte kalma ve takip (R5, R6) ----------------------------------------


def test_hedefte_duran_ajanla_catisma():
    # A t=1'de (1,0)'da durur; B t=2'de oradan geçmeye çalışır.
    scen = make([Agent(0, (0, 0), (1, 0)), Agent(1, (3, 0), (0, 0))], rows=(".....",))
    plan = {0: [(0, 0), (1, 0)], 1: [(3, 0), (2, 0), (1, 0), (0, 0)]}
    report = validate(scen, plan)
    assert not report.valid
    assert report.violations[0].kind == DUGUM_CATISMASI
    assert report.violations[0].t == 2 and report.violations[0].cell == (1, 0)


def test_takip_serbest():
    # B'nin boşalttığı hücreye A aynı adımda girer: çatışma değil.
    scen = make([Agent(0, (0, 0), (2, 0)), Agent(1, (1, 0), (3, 0))], rows=("....",))
    plan = {0: [(0, 0), (1, 0), (2, 0)], 1: [(1, 0), (2, 0), (3, 0)]}
    assert validate(scen, plan).valid


def test_dort_ajanli_dongu_gecerli():
    scen = make(
        [
            Agent(0, (0, 0), (1, 0)),
            Agent(1, (1, 0), (1, 1)),
            Agent(2, (1, 1), (0, 1)),
            Agent(3, (0, 1), (0, 0)),
        ],
        rows=("..", ".."),
    )
    plan = {agent.id: [agent.start, agent.goal] for agent in scen.agents}
    assert validate(scen, plan).to_dict() == {
        "valid": True, "violations": [], "soc": 4, "makespan": 1,
    }


def test_ikiden_fazla_ajan_ayni_hucrede():
    # Üç ajan t=1'de (1,1)'de buluşur; her biri sonra farklı yöne gider.
    scen = make(
        [Agent(0, (0, 1), (1, 2)), Agent(1, (1, 0), (2, 1)), Agent(2, (2, 1), (0, 0))],
        rows=("...", "...", "..."),
    )
    plan = {
        0: [(0, 1), (1, 1), (1, 2)],
        1: [(1, 0), (1, 1), (2, 1)],
        2: [(2, 1), (1, 1), (1, 0), (0, 0)],
    }
    report = validate(scen, plan)
    assert [(v.kind, v.a1, v.a2, v.t) for v in report.violations] == [
        (DUGUM_CATISMASI, 0, 1, 1),
        (DUGUM_CATISMASI, 0, 2, 1),
    ]


# ---- maliyet (R9) -------------------------------------------------------------


def test_maliyet_son_varisa_gore():
    # Ajan t=1'de hedefe varır, t=2'de ayrılır, t=3'te döner: C = 3.
    scen = make([Agent(0, (0, 0), (1, 0))], rows=("...",))
    report = validate(scen, {0: [(0, 0), (1, 0), (2, 0), (1, 0)]})
    assert report.valid and report.soc == 3


def test_sondaki_hedef_beklemeleri_maliyete_eklenmez():
    scen = make([Agent(0, (0, 0), (1, 0))], rows=("...",))
    report = validate(scen, {0: [(0, 0), (1, 0), (1, 0), (1, 0)]})
    assert report.soc == 1


def test_baslangicta_hedefteki_ajanin_maliyeti_sifir():
    scen = make([Agent(0, (0, 0), (0, 0)), Agent(1, (1, 0), (2, 0))], rows=("...",))
    report = validate(scen, {0: [(0, 0)], 1: [(1, 0), (2, 0)]})
    assert report.valid and report.costs == {0: 0, 1: 1} and report.makespan == 1


# ---- tek ajan kuralları --------------------------------------------------------


def test_eksik_ajan(s001):
    report = validate(s001, {0: [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)]})
    assert kinds(report) == [EKSIK_AJAN] and report.violations[0].agent == 1


def test_bos_rota_eksik_sayilir(s001):
    assert EKSIK_AJAN in kinds(validate(s001, {0: [], 1: [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4)]}))


def test_bilinmeyen_ajan():
    scen = make([Agent(0, (0, 0), (1, 0))], rows=("...",))
    report = validate(scen, {0: [(0, 0), (1, 0)], 5: [(2, 0)]})
    assert kinds(report) == [BILINMEYEN_AJAN] and report.violations[0].agent == 5


def test_yanlis_baslangic_ve_hedef():
    scen = make([Agent(0, (0, 0), (2, 0))], rows=("...",))
    assert kinds(validate(scen, {0: [(1, 0), (2, 0)]})) == [YANLIS_BASLANGIC]
    assert kinds(validate(scen, {0: [(0, 0), (1, 0)]})) == [YANLIS_HEDEF]


def test_engel_ve_sinir_disi(s001):
    plan = {
        0: [(0, 2), (1, 2), (1, 1), (1, 2), (2, 2), (3, 2), (4, 2)],  # (1,1) engel
        1: [(2, 0), (2, -1), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4)],  # y = -1
    }
    report = validate(s001, plan)
    found = {(v.kind, v.agent, v.t) for v in report.violations}
    assert (ENGEL, 0, 2) in found and (SINIR_DISI, 1, 1) in found


def test_capraz_ve_ziplama_hareketi_gecersiz():
    scen = make([Agent(0, (0, 0), (1, 1))], rows=("..", ".."))
    report = validate(scen, {0: [(0, 0), (1, 1)]})
    assert kinds(report) == [GECERSIZ_HAREKET]
    assert report.violations[0].to_dict() == {
        "kind": "GECERSIZ_HAREKET", "agent": 0, "from": [0, 0], "to": [1, 1], "t": 0,
    }


def test_gecersiz_planda_maliyet_yok(s001):
    report = validate(s001, {0: [(0, 2)], 1: [(2, 0)]})
    assert not report.valid and report.soc is None and report.makespan is None


@pytest.mark.parametrize(
    "plan, details",
    [
        ([], {}),
        ({False: [(0, 2), (1, 2)]}, {}),
        ({"0": [(0, 2), (1, 2)]}, {}),
        ({0: None}, {"agent": 0}),
        ({0: ""}, {"agent": 0}),
        ({0: [(False, 2)]}, {"agent": 0, "t": 0}),
        ({0: [(0, 2), (1.0, 2)]}, {"agent": 0, "t": 1}),
        ({0: [(0, 2, 3)]}, {"agent": 0, "t": 0}),
    ],
)
def test_bozuk_python_plani_gecersiz_raporlanir(s001, plan, details):
    assert validate(s001, plan).to_dict() == {
        "valid": False,
        "violations": [{"kind": GECERSIZ_PLAN_BICIMI, **details}],
        "soc": None,
        "makespan": None,
    }


# ---- JSON ---------------------------------------------------------------------


def test_plan_json_gidis_donus(tmp_path, s001):
    plan = {0: [(0, 2), (0, 2), (1, 2), (2, 2), (3, 2), (4, 2)], 1: [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4)]}
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(plan_to_dict(plan)), encoding="utf-8")
    assert load_plan(p) == plan
    assert validate(s001, load_plan(p)).soc == 9


def test_bozuk_plan_json():
    with pytest.raises(ValueError):
        plan_from_dict({"A": [[0, 0]]})
    with pytest.raises(ValueError):
        plan_from_dict({"0": [[0]]})


@pytest.mark.parametrize(
    "contents",
    [
        "[]",
        '{"0": [[0.9, 0], [1, 0]]}',
        '{"0": [[false, 0], [1, 0]]}',
        '{"0": [[0, 0], [1, 0, 99]]}',
        '{"0": ["00", "10"]}',
        '{"0": {}}',
        '{"0": [[0, 0]], "00": [[0, 0], [1, 0]]}',
        '{"0": [[0, 0]], "0": [[0, 0], [1, 0]]}',
    ],
)
def test_bozuk_plan_dosyasi_reddedilir(tmp_path, contents):
    path = tmp_path / "plan.json"
    path.write_text(contents, encoding="utf-8")

    with pytest.raises(ValueError):
        load_plan(path)


def test_dogrulayici_planlayici_ice_aktarmaz():
    source = (ROOT / "mapf" / "validate.py").read_text(encoding="utf-8")
    imports = [line for line in source.splitlines() if line.startswith(("import ", "from "))]
    assert all("mapf.core" in line or "mapf" not in line for line in imports)
