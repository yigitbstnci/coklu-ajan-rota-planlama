"""G-027 çapraz denetim ve birleşik analiz testleri.

Bozulma testleri kabul edilmiş kanıtın geçici bir kopyası üzerinde çalışır; asıl kanıt değişmez.
Teslim commit'i karşılaştırması gerçek Git nesnelerini okur. Sentetik satırlar yalnızca tablo
kurallarını sınar; deney sonucu değildir.
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import statistics
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load(name: str):
    path = REPO_ROOT / "scripts" / "g027" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"g027_{name}", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


capraz = _load("capraz")
OUT = REPO_ROOT / "docs" / "hafta-11" / "g-027"


@pytest.fixture(scope="module")
def real():
    problems, files = capraz.build(REPO_ROOT)
    return problems, files


@pytest.fixture
def copy_root(tmp_path):
    root = tmp_path / "kok"
    shutil.copytree(REPO_ROOT / "scenarios", root / "scenarios")
    for fam in capraz.FAMILIES:
        for key in ("evidence",):
            shutil.copytree(REPO_ROOT / fam[key], root / fam[key])
        for key in ("hash_list", "family_results"):
            (root / fam[key]).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO_ROOT / fam[key], root / fam[key])
    return root


def _audit(root):
    problems, _ = capraz.audit_all(root, capraz.git_blob)
    return problems


def _edit(path: Path, fn) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    fn(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def _run(root, task, rid):
    fam = next(f for f in capraz.FAMILIES if f["task"] == task)
    return root / fam["evidence"] / "runs" / f"{rid}.json"


# ---- gerçek küme ---------------------------------------------------------------


def test_gercek_54_kayit_denetimden_gecer(real):
    problems, files = real
    assert problems == []
    rows = (files["satirlar.csv"].decode("utf-8").strip().split("\n"))[1:]
    assert len(rows) == 54
    env = json.loads(files["envanter.json"])
    assert len(env["files"]) == 63 and all(f["git_match"] for f in env["files"])


def test_turetilmis_ciktilar_yeniden_uretilebilir(real):
    _, files = real
    for name, data in files.items():
        assert (OUT / name).read_bytes() == data, name


def test_her_satir_kaynak_koşuya_baglanir(real):
    _, files = real
    import csv
    import hashlib
    import io

    rows = list(csv.DictReader(io.StringIO(files["satirlar.csv"].decode("utf-8"))))
    assert len({r["run_id"] for r in rows}) == 54
    for r in rows:
        raw = (REPO_ROOT / r["raw_json"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == r["raw_sha256"]
        fam = next(f for f in capraz.FAMILIES if f["task"] == r["task"])
        assert r["delivery_commit"] == fam["delivery_commit"]
        assert r["experiment_id"] == json.loads((REPO_ROOT / fam["evidence"] / "metadata.json").read_text(encoding="utf-8"))["experiment_id"]


# ---- bağımsız kontrol hücreleri (her aileden) -------------------------------------


def _raw(task, rid):
    return json.loads(_run(REPO_ROOT, task, rid).read_text(encoding="utf-8"))


def _cell(real, map_type, n, method):
    groups = json.loads(real[1]["sonuclar.json"])["groups"]
    return next(g for g in groups if g["map_type"] == map_type and g["agent_count"] == n and g["method"] == method)


def test_kontrol_hucresi_rastgele_8_cbs_sure_medyani(real):
    times = [_raw("G-024", f"main-random-a08-s{s}-cbs")["planning_time_s"] for s in (11, 22, 33)]
    cell = _cell(real, "random", 8, "cbs")
    assert cell["median_planning_time_s_solved"] == statistics.median(times)
    assert cell["n_time"] == 3


def test_kontrol_hucresi_depo_8_pp_soc_medyani_ve_esleşme(real):
    socs = {s: _raw("G-025", f"main-warehouse-a08-s{s}-pp")["result"]["soc"] for s in (11, 22, 33)}
    cbs = {s: _raw("G-025", f"main-warehouse-a08-s{s}-cbs")["result"]["soc"] for s in (11, 22, 33)}
    assert _cell(real, "warehouse", 8, "pp")["median_soc_solved"] == statistics.median(socs.values())
    summary = next(s for s in json.loads(real[1]["sonuclar.json"])["pair_summary"]
                   if s["map_type"] == "warehouse" and s["agent_count"] == 8)
    assert summary["soc_diffs"] == [socs[s] - cbs[s] for s in (11, 22, 33)]


def test_kontrol_hucresi_darbogaz_8_cbs_payda_ve_za(real):
    statuses = [_raw("G-026", f"main-bottleneck-a08-s{s}-cbs")["result"]["status"] for s in (11, 22, 33)]
    cell = _cell(real, "bottleneck", 8, "cbs")
    assert (cell["solved"], cell["denominator"], cell["timeouts"]) == (
        statuses.count("COZULDU"), 3, statuses.count("ZAMAN_ASIMI"))
    solved_t = [_raw("G-026", f"main-bottleneck-a08-s{s}-cbs")["planning_time_s"]
                for s, st in zip((11, 22, 33), statuses) if st == "COZULDU"]
    assert cell["median_planning_time_s_solved"] == statistics.median(solved_t)  # zaman aşımı dahil değil


def test_grafik_verisi_tabloyla_ayni(real):
    import re

    _, files = real
    res = json.loads(files["sonuclar.json"])
    for name, key in (("basari.svg", "success_rate"), ("sure.svg", "median_planning_time_s_solved")):
        desc = json.loads(re.search(r"<desc>(.*)</desc>", files[name].decode("utf-8")).group(1))
        for d in desc:
            g = next(g for g in res["groups"] if g["map_type"] == d["map_type"]
                     and g["agent_count"] == d["agent_count"] and g["method"] == d["method"])
            assert d["value"] == g[key]
    desc = json.loads(re.search(r"<desc>(.*)</desc>", files["soc-farki.svg"].decode("utf-8")).group(1))
    for d in desc:
        s = next(s for s in res["pair_summary"] if s["map_type"] == d["map_type"] and s["agent_count"] == d["agent_count"])
        assert (d["mean_soc_diff"], d["matched"]) == (s["mean_soc_diff"], s["matched"])


def test_pp_ust_seviyeye_sifir_atanmaz(real):
    groups = json.loads(real[1]["sonuclar.json"])["groups"]
    assert all(g["median_high_level_nodes"] is None for g in groups if g["method"] == "pp")
    assert "uygulanamaz" in real[1]["sonuclar.md"].decode("utf-8")


# ---- bozulma yakalama -----------------------------------------------------------------


def test_farkli_makine_ve_surum_yakalanir(copy_root):
    meta = copy_root / capraz.FAMILIES[1]["evidence"] / "metadata.json"
    _edit(meta, lambda m: m["environment"].update(cpu_model="Apple M3", python_version="3.13.0"))
    problems = _audit(copy_root)
    assert any("G-025" in p and "cpu_model" in p and "farklı makine" in p for p in problems)
    assert any("python_version" in p for p in problems)


def test_farkli_uretim_commiti_yakalanir(copy_root):
    meta = copy_root / capraz.FAMILIES[2]["evidence"] / "metadata.json"
    _edit(meta, lambda m: m["environment"]["git"].update(commit="0" * 40))
    assert any("G-026" in p and "üretim commit" in p for p in _audit(copy_root))


def test_bozuk_hash_yakalanir(copy_root):
    path = _run(copy_root, "G-024", "main-random-a04-s22-pp")
    path.write_bytes(path.read_bytes().replace(b'"seed": 22', b'"seed":  22'))
    problems = _audit(copy_root)
    assert any("SHA-256 hash listesiyle uyuşmuyor" in p for p in problems)
    assert any("teslim commit" in p for p in problems)


def test_kayip_kosu_yakalanir(copy_root):
    _run(copy_root, "G-025", "main-warehouse-a02-s11-cbs").unlink()
    problems = _audit(copy_root)
    assert any("ham kayıt yok" in p for p in problems)
    assert any("benzersiz koşu sayısı 53" in p for p in problems)


def test_yinelenen_kosu_yakalanir(copy_root, monkeypatch):
    monkeypatch.setattr(capraz, "FAMILIES", (capraz.FAMILIES[0], capraz.FAMILIES[0], capraz.FAMILIES[2]))
    problems = _audit(copy_root)
    assert any("yinelenen koşu" in p for p in problems)
    assert any("çakışıyor" in p for p in problems)


def test_gecersiz_rota_ve_yanlis_maliyet_yakalanir(copy_root):
    p1 = _run(copy_root, "G-026", "main-bottleneck-a04-s22-cbs")

    def through_wall(r):
        path = r["result"]["plan"]["0"]
        path[2] = [16, 0]  # duvar hücresi

    _edit(p1, through_wall)
    p2 = _run(copy_root, "G-024", "main-random-a08-s11-cbs")
    _edit(p2, lambda r: r["result"].update(soc=r["result"]["soc"] - 1))
    problems = _audit(copy_root)
    assert any("main-bottleneck-a04-s22-cbs" in p and "doğrulamadan geçmedi" in p for p in problems)
    assert any("main-random-a08-s11-cbs" in p and "maliyet yeniden hesapla" in p for p in problems)


def test_zaman_asimi_kuralllari_ve_pp_sayac_yakalanir(copy_root):
    _edit(_run(copy_root, "G-026", "main-bottleneck-a08-s22-cbs"), lambda r: r["result"].update(soc=0))
    _edit(_run(copy_root, "G-025", "main-warehouse-a04-s11-pp"),
          lambda r: r["result"]["stats"].update(high_level_nodes=0))
    problems = _audit(copy_root)
    assert any("a08-s22-cbs" in p and "başarısız koşuda maliyet" in p for p in problems)
    assert any("PP üst seviye" in p for p in problems)


# ---- tablo kuralları (sentetik; deney sonucu değil) -------------------------------------


def _row(map_type, n, seed, method, st, soc=None, mk=None, t=0.01, hl=None):
    return {
        "map_type": map_type, "agent_count": n, "seed": seed, "method": method, "status": st,
        "scenario_id": f"{map_type}-a{n:02d}-s{seed}", "planning_time_s": t, "soc": soc, "makespan": mk,
        "low_level_expanded": None if st in ("GECERSIZ_SENARYO", "HATA") else 10,
        "high_level_nodes": hl if method == "cbs" else None,
    }


def test_payda_medyan_ve_eslesme_kurallari():
    rows = []
    for fam in capraz.FAMILIES:
        for n in capraz.AGENT_COUNTS:
            for s in capraz.SEEDS:
                rows.append(_row(fam["map_type"], n, s, "pp", "COZULDU", 10, 5, 0.1))
                rows.append(_row(fam["map_type"], n, s, "cbs", "COZULDU", 9, 5, 0.2, hl=1))
    # random 2 ajan: CBS'de bir zaman aşımı, bir geçersiz girdi
    rows[1] = _row("random", 2, 11, "cbs", "ZAMAN_ASIMI", t=30.0, hl=50)
    rows[3] = _row("random", 2, 22, "cbs", "GECERSIZ_SENARYO", t=None)
    table = capraz.group_table(rows)
    c = next(t for t in table if t["map_type"] == "random" and t["agent_count"] == 2 and t["method"] == "cbs")
    assert (c["solved"], c["denominator"], c["timeouts"], c["invalid_input"]) == (1, 2, 1, 1)
    assert c["median_planning_time_s_solved"] == 0.2 and c["n_time"] == 1  # zaman aşımı medyana girmez
    pairs, summary = capraz.matched_costs(rows)
    s = next(s for s in summary if s["map_type"] == "random" and s["agent_count"] == 2)
    assert s["matched"] == 1 and s["soc_diffs"] == [1]


def test_eslesme_yoksa_sahte_sifir_yok():
    rows = [_row("random", 2, s, m, "ZAMAN_ASIMI", t=30.0, hl=1) for s in capraz.SEEDS for m in ("pp", "cbs")]
    _, summary = capraz.matched_costs(rows)
    s = summary[0]
    assert s["matched"] == 0 and s["mean_soc_diff"] is None and s["sum_soc_diff"] is None
    t = capraz.group_table(rows)[0]
    assert t["success_rate"] == 0 and t["median_planning_time_s_solved"] is None


@pytest.mark.parametrize("mode", ["timeout", "unmatched"])
def test_bos_orneklerde_grafikler_uretilir(mode):
    """Tamamen boş süre/eşleşme kümeleri de sıfır sonuç uydurmadan çizilir."""
    import re
    import xml.etree.ElementTree as ET

    rows = [
        _row(fam["map_type"], n, seed, method,
             "COZULDU" if mode == "unmatched" and method == "pp" else "ZAMAN_ASIMI",
             soc=10 if mode == "unmatched" and method == "pp" else None,
             mk=5 if mode == "unmatched" and method == "pp" else None,
             t=0.1 if mode == "unmatched" and method == "pp" else 30.0, hl=1)
        for fam in capraz.FAMILIES for n in capraz.AGENT_COUNTS
        for seed in capraz.SEEDS for method in capraz.METHODS
    ]
    table = capraz.group_table(rows)
    _, summary = capraz.matched_costs(rows)
    duration = capraz.time_svg(table)
    cost = capraz.soc_svg(summary)
    ET.fromstring(duration)
    ET.fromstring(cost)
    assert "başarı yok" in duration and "ortak çözüm yok" in cost
    cost_data = json.loads(re.search(r"<desc>(.*)</desc>", cost).group(1))
    assert all(d["mean_soc_diff"] is None and d["matched"] == 0 for d in cost_data)
    if mode == "timeout":
        time_data = json.loads(re.search(r"<desc>(.*)</desc>", duration).group(1))
        assert all(d["value"] is None for d in time_data)


def test_eksik_kayitta_build_analiz_uretmez(copy_root):
    _run(copy_root, "G-025", "main-warehouse-a02-s11-cbs").unlink()
    problems, files = capraz.build(copy_root)
    assert any("ham kayıt yok" in p for p in problems)
    assert files == {}
