"""G-020 denetimi. Bütün bozulmalar kanıtların geçici kopyalarındadır."""

import csv
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from mapf import runner
from mapf.experiments.execute import verify_output
from mapf.experiments.matrix import PILOT_SCENARIOS
from scripts import audit_pilot

REPO_ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = REPO_ROOT / audit_pilot.DELIVERY_PATH
PP = "pilot-S-001-pp"
CBS_TIMEOUT = "pilot-S-002-koridor-cbs"


def git(repo, *args):
    command = ["git", "-c", "user.name=Pilot Test", "-c", "user.email=pilot@example.invalid"]
    return subprocess.run(
        [*command, "-c", "commit.gpgsign=false", *args],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


@pytest.fixture(scope="session")
def archived_pilot(tmp_path_factory):
    # Tam geçmişi olmayan çalışma kopyalarında da gerçek Git nesnesi okuması sınanır.
    repo = tmp_path_factory.mktemp("pilot-git")
    git(repo, "init", "--template=", "--quiet")
    git(repo, "commit", "--allow-empty", "-m", "No pilot scenarios")
    for rel in PILOT_SCENARIOS:
        target = repo / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / rel, target)
    git(repo, "add", "scenarios")
    git(repo, "commit", "-m", "Production scenarios")
    production = git(repo, "rev-parse", "HEAD")

    archived = shutil.copytree(EVIDENCE, repo / audit_pilot.DELIVERY_PATH)
    edit_json(archived / "metadata.json", lambda meta: meta["environment"]["git"].update(commit=production))
    git(repo, "add", audit_pilot.DELIVERY_PATH)
    git(repo, "commit", "-m", "Pilot delivery")
    delivery = git(repo, "rev-parse", "HEAD")

    # Araç çalışma ağacını kullanırsa olumlu test de başarısız olmalı.
    (repo / PILOT_SCENARIOS[0]).write_text("geçersiz senaryo", encoding="utf-8")
    return repo, production, delivery


@pytest.fixture
def evidence(tmp_path, archived_pilot, monkeypatch):
    repo, _, _ = archived_pilot
    monkeypatch.setattr(audit_pilot, "REPO_ROOT", repo)
    return shutil.copytree(repo / audit_pilot.DELIVERY_PATH, tmp_path / "pilot")


def edit_json(path, update):
    value = json.loads(path.read_bytes())
    update(value)
    path.write_text(json.dumps(value), encoding="utf-8")


def edit_csv(evidence, run_id, **updates):
    path = evidence / "summary.csv"
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = reader.fieldnames
        rows = list(reader)
    for row in rows:
        if row["run_id"] == run_id:
            row.update(updates)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def audit(evidence, *args):
    return audit_pilot.main([str(evidence), *args])


def test_pilot_passes_read_only_without_planners(evidence, archived_pilot, monkeypatch, capsys):
    _, production, delivery = archived_pilot
    def unexpected_planner(*args, **kwargs):
        pytest.fail("Denetim planlayıcı çağırdı")

    for method in ("pp", "cbs"):
        monkeypatch.setitem(runner.PLANNERS, method, unexpected_planner)
    before = {p.relative_to(evidence): p.read_bytes() for p in evidence.rglob("*") if p.is_file()}

    assert audit(evidence, "--production-commit", production, "--delivery-commit", delivery) == 0

    output = capsys.readouterr().out
    assert "6/6" in output
    assert "4/4" in output
    assert production in output
    assert delivery in output
    assert output.count("SHA-256 ") == 8
    assert before == {p.relative_to(evidence): p.read_bytes() for p in evidence.rglob("*") if p.is_file()}


@pytest.mark.parametrize(
    ("path", "message"),
    [
        ("metadata.json", "metadata.json"),
        ("summary.csv", "summary.csv"),
        (f"runs/{PP}.json", PP),
    ],
)
def test_missing_evidence_fails(evidence, capsys, path, message):
    (evidence / path).unlink()

    assert audit(evidence) == 1

    assert message in capsys.readouterr().err


def test_summary_alone_disagrees_with_raw_json(evidence, capsys):
    edit_csv(evidence, PP, soc="10")

    assert audit(evidence) == 1

    assert "CSV ile ham JSON farklı" in capsys.readouterr().err


def test_csv_link_must_match_the_expected_raw_path(evidence, capsys):
    edit_csv(evidence, PP, raw_json="../outside.json")

    assert audit(evidence) == 1

    assert "raw_json" in capsys.readouterr().err


def test_duplicate_completed_run_fails(evidence, capsys):
    edit_json(evidence / "metadata.json", lambda meta: meta["completed_runs"].append(PP))
    assert verify_output(evidence)

    assert audit(evidence) == 1

    assert "completed_runs" in capsys.readouterr().err


def test_agreeing_fake_hash_fails_against_git_scenario(evidence, capsys):
    digest = "0" * 64

    def wrong_hash(meta):
        for spec in meta["planned_runs"]:
            if spec["scenario_id"] == "S-001":
                spec["scenario_sha256"] = digest

    edit_json(evidence / "metadata.json", wrong_hash)
    for method in ("pp", "cbs"):
        run_id = f"pilot-S-001-{method}"
        edit_json(
            evidence / f"runs/{run_id}.json",
            lambda raw: raw["spec"].update(scenario_sha256=digest),
        )
        edit_csv(evidence, run_id, scenario_sha256=digest)
    assert verify_output(evidence) == []

    assert audit(evidence) == 1

    assert "SHA-256 uyuşmazlığı" in capsys.readouterr().err


def test_missing_production_commit_does_not_use_the_worktree(evidence, capsys):
    edit_json(
        evidence / "metadata.json",
        lambda meta: meta["environment"]["git"].update(commit="0" * 40),
    )

    assert audit(evidence) == 1

    assert "üretim commit" in capsys.readouterr().err


def test_missing_scenario_in_existing_commit_fails(evidence, archived_pilot, capsys):
    repo, production, _ = archived_pilot
    no_scenarios = git(repo, "rev-parse", f"{production}^")
    edit_json(
        evidence / "metadata.json",
        lambda meta: meta["environment"]["git"].update(commit=no_scenarios),
    )

    assert audit(evidence) == 1

    assert "üretim commit'i scenarios/S-001.json" in capsys.readouterr().err


def test_pinned_production_mismatch_fails(evidence, archived_pilot, capsys):
    _, _, delivery = archived_pilot

    assert audit(evidence, "--production-commit", delivery) == 1

    assert "üretim commit" in capsys.readouterr().err


def test_pinned_delivery_bytes_must_match(evidence, archived_pilot, capsys):
    _, _, delivery = archived_pilot
    path = evidence / "metadata.json"
    path.write_bytes(path.read_bytes() + b"\n")
    assert verify_output(evidence) == []

    assert audit(evidence, "--delivery-commit", delivery) == 1

    assert "teslim commit" in capsys.readouterr().err


def test_unchanged_embedded_valid_report_cannot_hide_invalid_route(evidence, capsys):
    edit_json(
        evidence / f"runs/{PP}.json",
        lambda raw: raw["result"]["plan"]["0"].__setitem__(0, [0, 0]),
    )
    assert verify_output(evidence) == []

    assert audit(evidence) == 1

    assert "YANLIS_BASLANGIC" in capsys.readouterr().err


def test_agreeing_but_wrong_cost_fails(evidence, capsys):
    def wrong_cost(raw):
        raw["result"]["soc"] = 15
        raw["result"]["validation"]["soc"] = 15

    edit_json(evidence / f"runs/{PP}.json", wrong_cost)
    edit_csv(evidence, PP, soc="15")
    assert verify_output(evidence) == []

    assert audit(evidence) == 1

    assert "SoC/makespan" in capsys.readouterr().err


def test_waits_after_permanent_arrival_do_not_add_to_cost(evidence):
    edit_json(
        evidence / f"runs/{PP}.json",
        lambda raw: raw["result"]["plan"]["0"].extend([[4, 2]] * 5),
    )

    assert audit(evidence) == 0


@pytest.mark.parametrize(
    ("mutate", "csv_updates", "message"),
    [
        (lambda raw: raw.update(planning_time_s=0.0), {"planning_time_s": "0.0"}, "runtime_s"),
        (lambda raw: raw.update(outer_wall_time_s=0.0), {"outer_wall_time_s": "0.0"}, "outer_wall_time_s"),
        (
            lambda raw: raw["result"]["stats"].update(high_level_nodes=0),
            {"high_level_nodes": "0"},
            "PP üst seviye",
        ),
        (
            lambda raw: raw["result"]["stats"].update(low_level_expanded=-1),
            {"low_level_expanded": "-1"},
            "low_level_expanded",
        ),
    ],
)
def test_agreeing_but_invalid_timing_or_counters(evidence, capsys, mutate, csv_updates, message):
    edit_json(evidence / f"runs/{PP}.json", mutate)
    edit_csv(evidence, PP, **csv_updates)
    assert verify_output(evidence) == []

    assert audit(evidence) == 1

    assert message in capsys.readouterr().err


def test_timeout_with_planner_overrun_fails(evidence, capsys):
    def overrun(raw):
        raw.update(planning_time_s=31.0, runner_wall_time_s=31.1, outer_wall_time_s=31.2)
        raw["result"]["stats"]["runtime_s"] = 31.0
        raw["result"]["wall_time_s"] = 31.1

    edit_json(evidence / f"runs/{CBS_TIMEOUT}.json", overrun)
    edit_csv(evidence, CBS_TIMEOUT, planning_time_s="31.0", runner_wall_time_s="31.1", outer_wall_time_s="31.2")
    assert verify_output(evidence) == []

    assert audit(evidence) == 1

    assert "planlama süre sınırı" in capsys.readouterr().err


def test_solved_cbs_generated_count_includes_terminal_node(evidence, capsys):
    run_id = "pilot-S-001-cbs"
    edit_json(
        evidence / f"runs/{run_id}.json",
        lambda raw: raw["result"]["stats"].update(high_level_generated=1),
    )
    edit_csv(evidence, run_id, high_level_generated="1")
    assert verify_output(evidence) == []

    assert audit(evidence) == 1

    assert "çatışmasız son düğüm" in capsys.readouterr().err


def test_unsolvable_label_does_not_replace_timeout(evidence, capsys):
    edit_json(
        evidence / f"runs/{CBS_TIMEOUT}.json",
        lambda raw: raw["result"].update(status="COZUMSUZ"),
    )
    edit_csv(evidence, CBS_TIMEOUT, status="COZUMSUZ")
    assert verify_output(evidence) == []

    assert audit(evidence) == 1

    assert "koşu durumu" in capsys.readouterr().err


def test_unsuccessful_run_must_have_no_plan(evidence, capsys):
    edit_json(
        evidence / f"runs/{CBS_TIMEOUT}.json",
        lambda raw: raw["result"].update(plan={"0": [[0, 0]]}),
    )
    assert verify_output(evidence) == []

    assert audit(evidence) == 1

    assert "plan ve maliyet" in capsys.readouterr().err
