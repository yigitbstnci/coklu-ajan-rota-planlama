"""G-026 araçlarının testleri: aile seçimi, denetimin bozulmayı yakalaması ve analiz kuralları.

Denetim testleri depodaki gerçek kanıtın geçici kopyası üzerinde çalışır; kopya bozulur,
asıl kanıt değişmez. Analiz kuralları ayrıca sentetik kayıtlarla sınanır (deney sonucu değildir).
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent

def _load(name: str):
    """Araçları benzersiz adla yükler; diğer ailelerin aynı adlı betikleriyle çakışmaz."""
    path = REPO_ROOT / "scripts" / "g026" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"g026_{name}", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


analiz = _load("analiz")
calistir = _load("calistir")
denetle = _load("denetle")

from mapf.experiments.matrix import build_matrix  # noqa: E402

EVIDENCE = REPO_ROOT / "docs" / "hafta-11" / "kanit" / "g-026-bottleneck"
PRODUCTION = "b5eb4c586efc2745a4117a9495950fcf61d570d3"
MANIFEST_SHA = "f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5"
needs_evidence = pytest.mark.skipif(not EVIDENCE.is_dir(), reason="G-026 kanıtı yok")


# ---- çalıştırıcı seçimi -------------------------------------------------------


def test_aile_secimi_18_kosu_9_senaryo():
    chosen = calistir.select_family(build_matrix(REPO_ROOT, groups=("main",)))
    assert len(chosen) == 18
    assert {s.map_type for s in chosen} == {"bottleneck"}
    assert len({s.scenario_id for s in chosen}) == 9
    assert {s.method for s in chosen} == {"pp", "cbs"}


def test_aile_secimi_eksik_kosuyu_reddeder():
    specs = [s for s in build_matrix(REPO_ROOT, groups=("main",)) if s.run_id != "main-bottleneck-a04-s22-cbs"]
    with pytest.raises(SystemExit, match="18 koşu"):
        calistir.select_family(specs)


# ---- denetim ----------------------------------------------------------------------


@pytest.fixture
def evidence_copy(tmp_path):
    target = tmp_path / "kanit"
    shutil.copytree(EVIDENCE, target)
    return target


def _audit(path):
    return denetle.audit(path, REPO_ROOT, PRODUCTION, MANIFEST_SHA)


def _edit(path: Path, fn) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    fn(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


@needs_evidence
def test_gercek_kanit_denetimden_gecer():
    assert _audit(EVIDENCE) == []


@needs_evidence
def test_yanlis_commit_ve_manifest_yakalanir():
    assert any("üretim commit" in p for p in denetle.audit(EVIDENCE, REPO_ROOT, "0" * 40, MANIFEST_SHA))
    assert any("manifest" in p for p in denetle.audit(EVIDENCE, REPO_ROOT, PRODUCTION, "0" * 64))


@needs_evidence
def test_bozuk_rota_yakalanir(evidence_copy):
    run = evidence_copy / "runs" / "main-bottleneck-a04-s11-cbs.json"

    def jump(rec):
        path = rec["result"]["plan"]["0"]
        path[3] = [path[3][0] + 5, path[3][1]]  # ışınlanma

    _edit(run, jump)
    assert any("bağımsız doğrulamadan geçmedi" in p for p in _audit(evidence_copy))


@needs_evidence
def test_uyumlu_ama_yanlis_maliyet_yakalanir(evidence_copy):
    # CSV ve JSON birlikte değiştirilir: ortak tutarlılık denetimi geçer, yeniden hesap yakalar.
    rid = "main-bottleneck-a02-s33-pp"
    _edit(evidence_copy / "runs" / f"{rid}.json", lambda r: r["result"].update(soc=r["result"]["soc"] - 1))
    csv_path = evidence_copy / "summary.csv"
    lines = csv_path.read_text(encoding="utf-8").split("\n")
    header = lines[0].split(",")
    idx = header.index("soc")
    for i, line in enumerate(lines):
        if line.startswith(rid + ","):
            cells = line.split(",")
            cells[idx] = str(int(cells[idx]) - 1)
            lines[i] = ",".join(cells)
    csv_path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    problems = _audit(evidence_copy)
    assert any("maliyet yeniden hesapla uyuşmuyor" in p for p in problems)
    assert not any("CSV ile ham JSON farklı" in p for p in problems)


@needs_evidence
def test_eksik_kayit_ve_pp_ust_sayac_yakalanir(evidence_copy):
    _edit(
        evidence_copy / "runs" / "main-bottleneck-a08-s22-pp.json",
        lambda r: r["result"]["stats"].update(high_level_nodes=0),
    )
    assert any("PP üst seviye" in p for p in _audit(evidence_copy))
    (evidence_copy / "runs" / "main-bottleneck-a02-s11-cbs.json").unlink()
    assert any("ham" in p for p in _audit(evidence_copy))


@needs_evidence
def test_degisen_senaryo_yakalanir(evidence_copy, tmp_path):
    root = tmp_path / "kok"
    shutil.copytree(REPO_ROOT / "scenarios", root / "scenarios")
    target = root / "scenarios" / "generated" / "bottleneck-a02-s11.json"
    target.write_bytes(target.read_bytes() + b" ")
    problems = denetle.audit(EVIDENCE, root, PRODUCTION, MANIFEST_SHA)
    assert any("SHA-256" in p for p in problems)


# ---- analiz -------------------------------------------------------------------------


def _rec(sid, n, seed, method, st, soc=None, mk=None, t=0.01):
    return {
        "run_id": f"main-{sid}-{method}",
        "scenario_id": sid,
        "agent_count": n,
        "seed": seed,
        "method": method,
        "status": st,
        "known_unsolvable": False,
        "planning_time_s": t,
        "soc": soc,
        "makespan": mk,
        "low_level_expanded": 10,
        "low_level_calls": 1,
        "high_level_nodes": None if method == "pp" else 2,
        "high_level_generated": None if method == "pp" else 3,
    }


SENTETIK = [
    _rec("x-a02-s11", 2, 11, "pp", "COZULDU", 10, 6, 0.1),
    _rec("x-a02-s11", 2, 11, "cbs", "ZAMAN_ASIMI", t=30.0),
    _rec("x-a02-s22", 2, 22, "pp", "COZUM_BULUNAMADI"),
    _rec("x-a02-s22", 2, 22, "cbs", "COZULDU", 12, 7, 0.3),
    _rec("x-a02-s33", 2, 33, "pp", "COZULDU", 9, 5, 0.2),
    _rec("x-a02-s33", 2, 33, "cbs", "COZULDU", 8, 5, 0.4),
]


def test_analiz_paydasi_medyan_ve_eslesme():
    s = analiz.summarize(SENTETIK)
    g = {(x["agent_count"], x["method"]): x for x in s["groups"]}
    assert (g[(2, "pp")]["solved"], g[(2, "pp")]["denominator"]) == (2, 3)
    assert g[(2, "cbs")]["timeouts"] == 1
    assert g[(2, "pp")]["median_planning_time_s_solved"] == pytest.approx(0.15)  # yalnızca başarılılar
    assert g[(4, "pp")]["success_rate"] is None and g[(4, "pp")]["median_planning_time_s_solved"] is None
    assert g[(2, "pp")]["median_high_level_nodes"] is None  # PP: uygulanamaz, sıfır değil
    assert [m["scenario_id"] for m in s["matched"]] == ["x-a02-s33"]
    assert s["matched"][0]["soc_diff_pp_minus_cbs"] == 1


def test_veri_yoksa_grafikte_sahte_sifir_yok():
    only_fail = [_rec("y-a02-s11", 2, 11, m, "ZAMAN_ASIMI", t=30.0) for m in ("pp", "cbs")]
    s = analiz.summarize(only_fail)
    assert "Ortak çözüm yok" in analiz.soc_diff_svg(s)
    assert "başarı yok" in analiz.time_svg(s)
    md = analiz.to_markdown(s)
    assert "Karşılaştırılamadı" in md


@needs_evidence
def test_analiz_ciktisi_yeniden_uretilebilir():
    files = analiz.build(EVIDENCE)
    out = REPO_ROOT / "docs" / "hafta-11" / "g-026"
    for name, data in files.items():
        assert (out / name).read_bytes() == data, name


@needs_evidence
def test_zaman_asimina_maliyet_yazilmasi_yakalanir(evidence_copy):
    # Gerçek ZAMAN_ASIMI kaydına SoC yazılır: başarısız koşuda maliyet olmamalı.
    rid = "main-bottleneck-a08-s11-cbs"
    path = evidence_copy / "runs" / f"{rid}.json"
    assert json.loads(path.read_text(encoding="utf-8"))["result"]["status"] == "ZAMAN_ASIMI"
    _edit(path, lambda r: r["result"].update(soc=0, makespan=0))
    assert any(rid in p and "başarısız koşuda maliyet" in p for p in _audit(evidence_copy))
