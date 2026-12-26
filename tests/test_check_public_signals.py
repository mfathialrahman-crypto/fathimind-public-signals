"""The public snapshot checker refuses drift and handwritten liveness."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_public_signals as checker


def test_extract_version():
    assert checker.extract_version('VERSION = "2.2.27+pro"\n') == "2.2.27+pro"


def test_rejects_live_badge_and_handwritten_coverage(tmp_path: Path):
    (tmp_path / "README.md").write_text("Signals-Live 2.2.27+pro 100% coverage\n", encoding="utf-8")
    (tmp_path / "STATUS.md").write_text("2.2.27+pro CI green\n", encoding="utf-8")
    errors = checker.check(tmp_path, 'VERSION = "2.2.27+pro"\n', "--cov-fail-under=100\ncontents: read\n")
    assert any("Signals-Live" in error for error in errors)
    assert any("100% coverage" in error for error in errors)
    assert any("CI green" in error for error in errors)


def test_accepts_an_aligned_snapshot(tmp_path: Path):
    (tmp_path / "README.md").write_text("core 2.2.27+pro snapshot\n", encoding="utf-8")
    (tmp_path / "STATUS.md").write_text("core 2.2.27+pro snapshot\n", encoding="utf-8")
    errors = checker.check(
        tmp_path,
        'VERSION = "2.2.27+pro"\n',
        "permissions:\n  contents: read\n--cov-fail-under=100\n",
    )
    assert errors == []


def test_this_repository_makes_no_forbidden_claim():
    blob = (ROOT / "README.md").read_text(encoding="utf-8") + "\n" + (ROOT / "STATUS.md").read_text(encoding="utf-8")
    for phrase in checker.FORBIDDEN:
        assert phrase not in blob


def test_cli_against_sibling_core_when_present():
    version = ROOT.parent / "MFR-Adaptive-Intelligence-Core-Pro" / "version.py"
    workflow = ROOT.parent / "MFR-Adaptive-Intelligence-Core-Pro" / ".github/workflows/run-demo.yml"
    if not (version.is_file() and workflow.is_file()):
        return
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/check_public_signals.py"),
            "--root",
            str(ROOT),
            "--version-py",
            str(version),
            "--core-workflow",
            str(workflow),
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr


def test_missing_version_assignment():
    try:
        checker.extract_version("no version here\n")
    except ValueError as exc:
        assert "VERSION" in str(exc)
    else:
        raise AssertionError("expected ValueError")
