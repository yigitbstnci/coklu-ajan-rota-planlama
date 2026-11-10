import json
from pathlib import Path

import pytest

from mapf.core import Agent, Grid, Scenario, ScenarioFormatError, check_scenario, load_scenario, save_scenario

ROOT = Path(__file__).resolve().parent.parent
S001_PATH = ROOT / "scenarios" / "S-001.json"
S001_ROWS = (".....", ".#.#.", ".....", ".#.#.", ".....")


def make(agents, rows=S001_ROWS, **kwargs):
    return Scenario(id="test", grid=Grid.from_rows(rows), agents=tuple(agents), **kwargs)


# ---- dosya okuma/yazma ------------------------------------------------------


def test_s001_dosyasi_okunur():
    scen = load_scenario(S001_PATH)
    assert scen.id == "S-001"
    assert scen.grid.width == 5 and scen.grid.height == 5
    a, b = scen.agents
    assert (a.name, a.start, a.goal) == ("A", (0, 2), (4, 2))
    assert (b.name, b.start, b.goal) == ("B", (2, 0), (2, 4))
    assert scen.generator is None
    assert not scen.known_unsolvable


def test_s001_gecerli():
    assert check_scenario(load_scenario(S001_PATH)) == []


def test_yaz_oku_ayni_senaryo(tmp_path):
    scen = load_scenario(S001_PATH)
    out = tmp_path / "kopya.json"
    save_scenario(scen, out)
    assert load_scenario(out) == scen


def test_to_dict_g003_bicimiyle_ayni():
    data = json.loads(S001_PATH.read_text(encoding="utf-8"))
    assert load_scenario(S001_PATH).to_dict() == data


def test_known_unsolvable_ve_ek_alanlar_korunur():
    data = load_scenario(S001_PATH).to_dict()
    data["known_unsolvable"] = True
    data["not"] = "elle eklenmiş açıklama"
    scen = Scenario.from_dict(data)
    assert scen.known_unsolvable
    assert scen.to_dict() == data


@pytest.mark.parametrize(
    "bozuk",
    [
        lambda d: d.pop("agents"),
        lambda d: d["grid"].pop("rows"),
        lambda d: d["agents"][0].pop("goal"),
        lambda d: d["agents"][0].update(start=[0]),
        lambda d: d["agents"][0].update(start=[0.5, 2]),
        lambda d: d["grid"].update(width=6),
        lambda d: d.update(id=7),
    ],
)
def test_bozuk_yapi_reddedilir(bozuk):
    data = load_scenario(S001_PATH).to_dict()
    bozuk(data)
    with pytest.raises(ScenarioFormatError):
        Scenario.from_dict(data)


@pytest.mark.parametrize(
    "changes, field",
    [
        ({"grid": {"width": 1, "height": 1, "rows": "."}}, "grid.rows"),
        ({"grid": {"width": 1, "height": 1, "rows": {".": 0}}}, "grid.rows"),
        ({"grid": {"width": 1, "height": 1, "rows": [["."]]}}, "grid.rows"),
        ({"agents": {}}, "agents"),
        ({"agents": ""}, "agents"),
        ({"generator": "random"}, "generator"),
        ({"generator": []}, "generator"),
    ],
)
def test_json_alan_turleri_denetlenir(tmp_path, changes, field):
    data = load_scenario(S001_PATH).to_dict()
    data.update(changes)
    path = tmp_path / "gecersiz.json"
    path.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(ScenarioFormatError, match=field):
        load_scenario(path)


def test_uretici_meta_verisi_yaz_oku(tmp_path):
    data = load_scenario(S001_PATH).to_dict()
    data["generator"] = {"type": "random", "params": {"density": 0.2}, "seed": 7, "version": "1"}
    path = tmp_path / "uretilen.json"

    save_scenario(Scenario.from_dict(data), path)

    assert load_scenario(path).to_dict() == data


S003_DATA = {
    "id": "S-003-cep",
    "grid": {"width": 5, "height": 2, "rows": [".....", "##.##"]},
    "agents": [
        {"id": 0, "name": "A", "start": [0, 0], "goal": [4, 0]},
        {"id": 1, "name": "B", "start": [4, 0], "goal": [0, 0]},
    ],
    "generator": None,
}


@pytest.mark.parametrize("value", ["false", "true", "False", "", 0, 1, None, [], {}])
def test_known_unsolvable_yalnizca_json_boolean(value):
    # Regresyon (PR #8 incelemesi): S-003'te metin olarak yazılan "false",
    # bool("false") == True yüzünden çözülebilir senaryoyu COZUMSUZ gösteriyordu.
    data = dict(S003_DATA, known_unsolvable=value)
    with pytest.raises(ScenarioFormatError, match="known_unsolvable"):
        Scenario.from_dict(data)


def test_s003_metin_false_artik_cozumsuz_sayilmaz(tmp_path):
    p = tmp_path / "S-003-cep.json"
    p.write_text(json.dumps(dict(S003_DATA, known_unsolvable="false")), encoding="utf-8")
    with pytest.raises(ScenarioFormatError):
        load_scenario(p)


@pytest.mark.parametrize("value, expected", [(True, True), (False, False)])
def test_known_unsolvable_boolean_degerleri(value, expected):
    scen = Scenario.from_dict(dict(S003_DATA, known_unsolvable=value))
    assert scen.known_unsolvable is expected
    assert check_scenario(scen) == []


def test_known_unsolvable_yoksa_false():
    scen = Scenario.from_dict(S003_DATA)
    assert scen.known_unsolvable is False
    assert "known_unsolvable" not in scen.to_dict()


def test_gecersiz_json_dosyasi(tmp_path):
    p = tmp_path / "bozuk.json"
    p.write_text("{ bu json değil", encoding="utf-8")
    with pytest.raises(ScenarioFormatError):
        load_scenario(p)


# ---- geçerlilik (G-002 Bölüm 6) ----------------------------------------------


def test_v2_ayni_hedef():
    # G-002 geçersiz örnek 1: B'nin hedefi A'nınkiyle aynı
    errors = check_scenario(make([Agent(0, (0, 2), (4, 2), "A"), Agent(1, (2, 0), (4, 2), "B")]))
    assert len(errors) == 1 and errors[0].startswith("V2")


def test_v2_ayni_baslangic():
    errors = check_scenario(make([Agent(0, (0, 2), (4, 2)), Agent(1, (0, 2), (2, 4))]))
    assert len(errors) == 1 and errors[0].startswith("V2")


def test_v1_hedef_engelde():
    # G-002 geçersiz örnek 2: A'nın hedefi (1, 1) engel
    errors = check_scenario(make([Agent(0, (0, 2), (1, 1), "A"), Agent(1, (2, 0), (2, 4), "B")]))
    assert len(errors) == 1 and errors[0].startswith("V1")


def test_v1_harita_disi():
    errors = check_scenario(make([Agent(0, (0, 2), (5, 2))]))
    assert len(errors) == 1 and errors[0].startswith("V1")


def test_v3_erisilemez_hedef():
    rows = ("..#.", "..#.", "..#.")
    errors = check_scenario(make([Agent(0, (0, 0), (3, 0))], rows=rows))
    assert len(errors) == 1 and errors[0].startswith("V3")


def test_bir_ajanin_baslangici_digerinin_hedefi_olabilir():
    # S-001-K: A (0,2)->(3,2), B (3,2)->(0,2) geçerli senaryodur
    agents = [Agent(0, (0, 2), (3, 2), "A"), Agent(1, (3, 2), (0, 2), "B")]
    assert check_scenario(make(agents)) == []


def test_koridor_gecerli_ama_cozumsuz():
    # G-002 Bölüm 6: V1-V3 sağlanır, ama ajanlar birbirinin yanından geçemez.
    # check_scenario çözülebilirliği iddia etmez.
    agents = [Agent(0, (0, 0), (2, 0), "A"), Agent(1, (2, 0), (0, 0), "B")]
    assert check_scenario(make(agents, rows=("...",), known_unsolvable=True)) == []


def test_kimlikler_sifirdan_ardisik_olmali():
    errors = check_scenario(make([Agent(0, (0, 2), (4, 2)), Agent(2, (2, 0), (2, 4))]))
    assert any("kimlik" in e for e in errors)


def test_ajansiz_senaryo_gecersiz():
    assert check_scenario(make([])) == ["Senaryoda ajan yok"]


def test_birden_fazla_hata_birlikte_raporlanir():
    agents = [Agent(0, (1, 1), (4, 2)), Agent(1, (2, 0), (4, 2))]
    errors = check_scenario(make(agents))
    assert {e[:2] for e in errors} == {"V1", "V2"}
