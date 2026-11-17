"""G-019: deney matrisi, çalıştırıcı, ham kayıt ve özet testleri.

Ana grup testleri G-018 sözleşmesine uyan küçük bir fixture manifestle çalışır.
Sahte planlayıcılar yalnızca kayıt yolunu sınar; ürettikleri değerler deney kanıtı değildir.
"""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
from pathlib import Path

import pytest

from mapf import runner
from mapf.core import status
from mapf.experiments import (
    ExperimentError,
    build_matrix,
    execute,
    load_manifest,
    matched_costs,
    read_summary,
    success_rates,
    verify_output,
)
from mapf.experiments.environment import collect_environment
from mapf.experiments.execute import CSV_COLUMNS
from mapf.experiments.matrix import (
    MAIN_AGENT_COUNTS,
    MAIN_MAP_TYPES,
    MAIN_SEEDS,
    PILOT_SCENARIOS,
    RunSpec,
    method_options,
    sha256_bytes,
)
from mapf.planners import PlannerResult

REPO_ROOT = Path(__file__).resolve().parent.parent
REAL_MANIFEST = REPO_ROOT / "scenarios" / "generated" / "manifest.json"


# ---- fixture depo -----------------------------------------------------------


def _small_scenario(sid: str, n: int) -> dict:
    """Engelsiz 10×2 harita; ajan i (i,0)'dan (i,1)'e gider."""
    return {
        "id": sid,
        "grid": {"width": 10, "height": 2, "rows": ["." * 10, "." * 10]},
        "agents": [{"id": i, "start": [i, 0], "goal": [i, 1]} for i in range(n)],
        "generator": {"name": "test-fixture", "version": "0"},
    }


def _write(path: Path, obj: dict) -> bytes:
    data = (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return data


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    for rel in PILOT_SCENARIOS:
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / rel, target)
    shutil.copyfile(REPO_ROOT / "scenarios" / "S-003-cep.json", root / "scenarios" / "S-003-cep.json")
    rows = []
    for m in MAIN_MAP_TYPES:
        for n in MAIN_AGENT_COUNTS:
            for s in MAIN_SEEDS:
                sid = f"{m}-a{n:02d}-s{s}"
                rel = f"scenarios/generated/{sid}.json"
                data = _write(root / rel, _small_scenario(sid, n))
                rows.append(
                    {
                        "scenario_id": sid,
                        "path": rel,
                        "sha256": hashlib.sha256(data).hexdigest(),
                        "map_type": m,
                        "agent_count": n,
                        "seed": s,
                        "generator_version": "fixture",
                        "parameters": {"width": 10, "height": 2},
                        "actual_obstacle_ratio": 0.0,
                    }
                )
    _write(root / "scenarios/generated/manifest.json", {"schema_version": 1, "scenarios": rows})
    return root


def _manifest(root: Path) -> dict:
    return json.loads((root / "scenarios/generated/manifest.json").read_text(encoding="utf-8"))


def _save_manifest(root: Path, manifest: dict) -> None:
    _write(root / "scenarios/generated/manifest.json", manifest)


# ---- dry-run / matris --------------------------------------------------------


def test_matris_6_pilot_54_ana_60(repo):
    specs = build_matrix(repo)
    assert len(specs) == 60
    assert sum(s.group == "pilot" for s in specs) == 6
    assert sum(s.group == "main" for s in specs) == 54
    assert len({s.run_id for s in specs}) == 60
    assert {s.method for s in specs} == {"pp", "cbs"}
    assert all("S-003-cep" not in s.scenario_path for s in specs)
    pilots = {s.scenario_id for s in specs if s.group == "pilot"}
    assert pilots == {"S-001", "S-001-K", "S-002-koridor"}


def test_yontem_esleri_ayni_dosya_ve_hash(repo):
    specs = build_matrix(repo)
    pairs: dict[str, set] = {}
    for s in specs:
        pairs.setdefault(s.scenario_id, set()).add((s.scenario_path, s.scenario_sha256))
    assert all(len(v) == 1 for v in pairs.values())
    for s in specs:
        assert sha256_bytes((repo / s.scenario_path).read_bytes()) == s.scenario_sha256


def test_g005_sabit_ayarlar(repo):
    for s in build_matrix(repo):
        assert s.time_limit_s == 30.0
        assert s.options["heuristic"] == "manhattan"
        assert s.options.get("priority") == ("id" if s.method == "pp" else None)


def test_pilot_grubu_manifest_gerektirmez(repo):
    (repo / "scenarios/generated/manifest.json").unlink()
    assert len(build_matrix(repo, groups=("pilot",))) == 6
    with pytest.raises(ExperimentError, match="manifesti bulunamadı"):
        build_matrix(repo)


@pytest.mark.skipif(not REAL_MANIFEST.exists(), reason="G-018 manifesti bu dalda yok")
def test_gercek_g018_manifesti():
    rows = load_manifest(REPO_ROOT)
    assert len(rows) == 27
    specs = build_matrix(REPO_ROOT)
    assert len(specs) == 60
    assert sum(s.group == "main" for s in specs) == 54


# ---- manifest denetimleri -----------------------------------------------------


def _mutate(repo, fn):
    m = _manifest(repo)
    fn(m)
    _save_manifest(repo, m)


@pytest.mark.parametrize(
    "mutation,message",
    [
        (lambda m: m.update(schema_version=2), "schema_version"),
        (lambda m: m["scenarios"][0].pop("sha256"), "eksik alan"),
        (lambda m: m["scenarios"][0].update(sha256="0" * 64), "SHA-256 uyuşmazlığı"),
        (lambda m: m["scenarios"].pop(), "eksik"),
        (lambda m: m["scenarios"].append(dict(m["scenarios"][0])), "tekrar eden"),
        (lambda m: m["scenarios"][0].update(map_type="maze"), "map_type"),
        (lambda m: m["scenarios"][0].update(path="../disari.json"), "göreli"),
        (lambda m: m["scenarios"][0].update(path="scenarios/generated/yok.json"), "bulunamadı"),
        (lambda m: m["scenarios"][0].update(agent_count=4), "ajan"),
    ],
)
def test_manifest_hatalari(repo, mutation, message):
    _mutate(repo, mutation)
    with pytest.raises(ExperimentError, match=message):
        load_manifest(repo)


def test_manifest_id_uyusmazligi(repo):
    m = _manifest(repo)
    row = m["scenarios"][0]
    data = _write(repo / row["path"], _small_scenario("baska-id", row["agent_count"]))
    row["sha256"] = hashlib.sha256(data).hexdigest()
    _save_manifest(repo, m)
    with pytest.raises(ExperimentError, match="id"):
        load_manifest(repo)


# ---- gerçek PP ile pilot doğrulama ----------------------------------------------


def test_pp_pilot_dogrulama(repo, tmp_path):
    specs = build_matrix(repo, groups=("pilot",), methods=("pp",))
    out = execute(specs, repo, tmp_path / "out", command=["test"])
    rows = {r["scenario_id"]: r for r in read_summary(out)}
    assert (rows["S-001"]["status"], rows["S-001"]["soc"], rows["S-001"]["makespan"]) == ("COZULDU", "9", "5")
    assert (rows["S-001-K"]["status"], rows["S-001-K"]["soc"]) == ("COZULDU", "8")
    s2 = rows["S-002-koridor"]
    assert s2["known_unsolvable"] == "true"
    assert s2["status"] == s2["planner_status"]  # PP'nin gerçek sonucu korunur
    assert s2["status"] != status.COZULDU
    assert s2["soc"] == "" and s2["makespan"] == ""
    assert all(r["high_level_nodes"] == "" for r in rows.values())  # PP için uygulanamaz
    assert verify_output(out) == []


# ---- sahte planlayıcılarla altı durum ----------------------------------------


def _fake_valid(scenario, time_limit_s, options):
    return runner.PLANNERS["pp"](scenario, time_limit_s, options)


def _fake_invalid(scenario, time_limit_s, options):
    plan = {a.id: [a.start] for a in scenario.agents}  # hedefe hiç gitmiyor
    return PlannerResult(status.COZULDU, plan, {"runtime_s": 0.0})


def _fake_timeout(scenario, time_limit_s, options):
    return PlannerResult(status.ZAMAN_ASIMI, None, {"runtime_s": 0.0})


def _fake_nosolution(scenario, time_limit_s, options):
    return PlannerResult(status.COZUM_BULUNAMADI, None, {"runtime_s": 0.0})


def _fake_error(scenario, time_limit_s, options):
    raise RuntimeError("sahte planlayıcı hatası")


FAKES = {
    "sahte_gecerli": _fake_valid,
    "sahte_gecersiz": _fake_invalid,
    "sahte_zaman": _fake_timeout,
    "sahte_yok": _fake_nosolution,
    "sahte_hata": _fake_error,
}


@pytest.fixture
def fakes(monkeypatch):
    for name, fn in FAKES.items():
        monkeypatch.setitem(runner.PLANNERS, name, fn)


def _spec(repo: Path, rel: str, method: str, group: str = "test", sid: str | None = None) -> RunSpec:
    sid = sid or Path(rel).stem
    return RunSpec(
        run_id=f"{group}-{sid}-{method}",
        group=group,
        method=method,
        scenario_id=sid,
        scenario_path=rel,
        scenario_sha256=sha256_bytes((repo / rel).read_bytes()),
        time_limit_s=30.0,
        options=method_options(method),
    )


def test_alti_durum_ayri_kaydedilir_basarisiza_maliyet_yazilmaz(repo, tmp_path, fakes):
    invalid = _small_scenario("gecersiz", 2)
    invalid["agents"][1]["goal"] = [0, 1]  # V2 ihlali
    _write(repo / "scenarios/test/gecersiz.json", invalid)
    (repo / "scenarios/test/bozuk.json").write_bytes(b"{ bozuk json")

    specs = [_spec(repo, "scenarios/S-001.json", m) for m in FAKES]
    specs.append(_spec(repo, "scenarios/test/gecersiz.json", "pp"))
    specs.append(_spec(repo, "scenarios/test/bozuk.json", "pp"))
    out = execute(specs, repo, tmp_path / "out")
    rows = {r["run_id"]: r for r in read_summary(out)}
    got = {rid.split("-", 1)[1]: r["status"] for rid, r in rows.items()}
    assert got == {
        "S-001-sahte_gecerli": status.COZULDU,
        "S-001-sahte_gecersiz": status.GECERSIZ_CIKTI,
        "S-001-sahte_zaman": status.ZAMAN_ASIMI,
        "S-001-sahte_yok": status.COZUM_BULUNAMADI,
        "S-001-sahte_hata": status.HATA,
        "gecersiz-pp": status.GECERSIZ_SENARYO,
        "bozuk-pp": status.GECERSIZ_SENARYO,
    }
    for r in rows.values():
        if r["status"] != status.COZULDU:
            assert r["soc"] == "" and r["makespan"] == ""
    hata = next(r for r in rows.values() if r["status"] == status.HATA)
    assert "sahte planlayıcı hatası" in hata["error"]
    assert rows["test-gecersiz-pp"]["planning_time_s"] == ""  # planlayıcı çalışmadı
    raw = json.loads((out / rows["test-bozuk-pp"]["raw_json"]).read_text(encoding="utf-8"))
    assert raw["result"]["scenario_errors"][0].startswith("Biçim hatası")
    raw_ok = json.loads((out / rows["test-S-001-sahte_gecerli"]["raw_json"]).read_text(encoding="utf-8"))
    assert raw_ok["result"]["plan"] is not None and raw_ok["result"]["validation"]["valid"] is True
    assert verify_output(out) == []


def test_ayri_senaryo_etiketi_durumu_degistirmez(repo, tmp_path, fakes):
    specs = [_spec(repo, "scenarios/S-002-koridor.json", "sahte_zaman")]
    rows = read_summary(execute(specs, repo, tmp_path / "out"))
    assert rows[0]["status"] == status.ZAMAN_ASIMI
    assert rows[0]["known_unsolvable"] == "true"


# ---- planlayıcı kaydı -------------------------------------------------------------


def test_kayitli_olmayan_planlayici_acik_hata(repo, tmp_path, monkeypatch):
    monkeypatch.delitem(runner.PLANNERS, "cbs")
    specs = build_matrix(repo, groups=("pilot",))
    with pytest.raises(ExperimentError, match="Planlayıcı mevcut değil: cbs"):
        execute(specs, repo, tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_cbs_ortak_kayit_uzerinden_kullanilir(repo, tmp_path, monkeypatch):
    calls = []

    def fake_cbs(scenario, time_limit_s, options):
        calls.append(options)
        return _fake_timeout(scenario, time_limit_s, options)

    monkeypatch.setitem(runner.PLANNERS, "cbs", fake_cbs)
    specs = build_matrix(repo, groups=("pilot",), methods=("cbs",))
    rows = read_summary(execute(specs, repo, tmp_path / "out"))
    assert len(calls) == 3 and calls[0] == {"heuristic": "manhattan"}
    assert {r["status"] for r in rows} == {status.ZAMAN_ASIMI}


# ---- çıktı dizini, hash ve tutarlılık ------------------------------------------------


def test_dolu_cikti_dizini_ezilmez(repo, tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    (out / "eski.txt").write_text("eski", encoding="utf-8")
    specs = build_matrix(repo, groups=("pilot",), methods=("pp",))
    with pytest.raises(ExperimentError, match="boş değil"):
        execute(specs, repo, out)
    assert (out / "eski.txt").read_text(encoding="utf-8") == "eski"
    assert sorted(p.name for p in out.iterdir()) == ["eski.txt"]


def test_hash_uyusmazligi_kosudan_once_hata(repo, tmp_path):
    specs = build_matrix(repo, groups=("pilot",), methods=("pp",))
    target = repo / "scenarios/S-001.json"
    target.write_bytes(target.read_bytes() + b"\n")
    with pytest.raises(ExperimentError, match="SHA-256 uyuşmazlığı"):
        execute(specs, repo, tmp_path / "out")
    assert not (tmp_path / "out").exists()


def test_kosu_sirasinda_degisen_dosya_deneyi_durdurur(repo, tmp_path, monkeypatch):
    specs = build_matrix(repo, groups=("pilot",), methods=("pp",))
    original = runner.PLANNERS["pp"]

    def tampering(scenario, time_limit_s, options):
        p = repo / "scenarios/S-001-K.json"
        p.write_bytes(p.read_bytes() + b" ")
        return original(scenario, time_limit_s, options)

    monkeypatch.setitem(runner.PLANNERS, "pp", tampering)
    out = tmp_path / "out"
    with pytest.raises(ExperimentError, match="SHA-256"):
        execute(specs, repo, out)
    meta = json.loads((out / "metadata.json").read_text(encoding="utf-8"))
    assert meta["status"] == "durduruldu"
    assert meta["completed_runs"] == ["pilot-S-001-pp"]
    assert verify_output(out) == []


def test_tutarlilik_denetimi_bozulmayi_bulur(repo, tmp_path):
    specs = build_matrix(repo, groups=("pilot",), methods=("pp",))
    out = execute(specs, repo, tmp_path / "out")
    assert verify_output(out) == []
    path = out / "summary.csv"
    text = path.read_text(encoding="utf-8").replace(",COZULDU,COZULDU,false,", ",COZULDU,COZULDU,true,", 1)
    path.write_text(text, encoding="utf-8")
    problems = verify_output(out)
    assert any("CSV ile ham JSON farklı" in p for p in problems)
    (out / "runs" / "pilot-S-001-pp.json").unlink()
    assert any("ham JSON" in p for p in verify_output(out))


def test_csv_json_metadata_baglantisi(repo, tmp_path):
    specs = build_matrix(repo, groups=("pilot", "main"), methods=("pp",))[:4]
    out = execute(specs, repo, tmp_path / "out", command=["python", "scripts/run_experiments.py"])
    meta = json.loads((out / "metadata.json").read_text(encoding="utf-8"))
    with open(out / "summary.csv", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert tuple(reader.fieldnames) == CSV_COLUMNS
        rows = list(reader)
    assert [r["run_id"] for r in rows] == meta["completed_runs"]
    for r in rows:
        raw = json.loads((out / r["raw_json"]).read_text(encoding="utf-8"))
        assert raw["experiment_id"] == meta["experiment_id"]
        assert raw["metadata_file"] == "metadata.json"
        assert raw["spec"]["scenario_sha256"] == r["scenario_sha256"]
        assert raw["planning_time_s"] == raw["result"]["stats"]["runtime_s"]
        assert raw["outer_wall_time_s"] >= raw["runner_wall_time_s"]
    assert meta["command"] == ["python", "scripts/run_experiments.py"]
    assert meta["status"] == "tamamlandi"
    assert meta["settings"]["time_limits_s"] == [30.0]


def test_ortam_bilgisi_eksikse_tahmin_edilmez(tmp_path):
    env = collect_environment(tmp_path)  # git deposu değil
    assert env["git"]["commit"] is None
    assert "git.commit" in env["missing"]
    for key in ("os", "python_version", "cpu_count", "ram_bytes", "packages"):
        assert key in env
    real = collect_environment(REPO_ROOT)
    assert real["git"]["commit"] and len(real["git"]["commit"]) == 40
    assert isinstance(real["git"]["dirty"], bool)


# ---- özet: payda ve eşleşmiş maliyet (test verisi, deney sonucu değil) ------------


SENTETIK = [
    {"group": "main", "method": "pp", "scenario_id": "a", "status": "COZULDU", "soc": "10", "makespan": "5"},
    {"group": "main", "method": "pp", "scenario_id": "b", "status": "ZAMAN_ASIMI", "soc": "", "makespan": ""},
    {"group": "main", "method": "pp", "scenario_id": "c", "status": "GECERSIZ_CIKTI", "soc": "", "makespan": ""},
    {"group": "main", "method": "pp", "scenario_id": "d", "status": "HATA", "soc": "", "makespan": ""},
    {"group": "main", "method": "pp", "scenario_id": "e", "status": "GECERSIZ_SENARYO", "soc": "", "makespan": ""},
    {"group": "main", "method": "cbs", "scenario_id": "a", "status": "COZULDU", "soc": "9", "makespan": "5"},
    {"group": "main", "method": "cbs", "scenario_id": "b", "status": "COZULDU", "soc": "12", "makespan": "6"},
    {"group": "main", "method": "cbs", "scenario_id": "c", "status": "COZUM_BULUNAMADI", "soc": "", "makespan": ""},
]


def test_basari_orani_paydasi_g005():
    rates = success_rates(SENTETIK)
    pp = rates[("main", "pp")]
    assert (pp["solved"], pp["denominator"], pp["invalid_input"]) == (1, 4, 1)
    assert pp["rate"] == 0.25
    cbs = rates[("main", "cbs")]
    assert (cbs["solved"], cbs["denominator"]) == (2, 3)


def test_maliyet_yalnizca_ikisinin_de_cozdugu_senaryolarda():
    matched = matched_costs(SENTETIK)
    assert [m["scenario_id"] for m in matched] == ["a"]
    assert matched[0]["soc"] == {"pp": 10, "cbs": 9}
    with pytest.raises(ValueError):
        matched_costs(SENTETIK, ("pp",))
