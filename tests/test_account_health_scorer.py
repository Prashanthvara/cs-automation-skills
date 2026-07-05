"""Plain-python tests: run with `python3 tests/test_account_health_scorer.py`."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "account-health-scorer" / "scripts" / "score.py"
FIXTURE = ROOT / "account-health-scorer" / "references" / "sample_portfolio.csv"


def run_scorer():
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(FIXTURE), "--as-of", "2026-07-01"],
        capture_output=True, text=True,
    )


def test_exits_cleanly_and_emits_all_queues():
    result = run_scorer()
    assert result.returncode == 0, result.stderr
    for section in ["## Act This Week", "## Monitor", "## Stable",
                    "## Expansion Candidates", "## This Week"]:
        assert section in result.stdout, f"missing section: {section}"


def test_engineered_risk_accounts_rank_first():
    out = run_scorer().stdout
    act = out.split("## Act This Week")[1].split("##")[0]
    for acct in ["CRUX-003", "FLUX-006", "IONX-009"]:
        assert acct in act, f"{acct} should be in Act This Week"
    assert "EMBR-005" not in act, "healthy account leaked into Act This Week"


def test_this_week_capped_at_eight_with_signal_reason_codes():
    out = run_scorer().stdout
    week = out.split("## This Week")[1]
    rows = [l for l in week.splitlines() if l.strip().startswith("- ")]
    assert 0 < len(rows) <= 8, f"action list has {len(rows)} rows"
    assert any("spend" in r or "utilization" in r or "tickets" in r
               or "qbr" in r for r in rows), "reason codes must name a signal"


if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"PASS  {name}")
            except AssertionError as e:
                failures += 1
                print(f"FAIL  {name}: {e}")
    sys.exit(1 if failures else 0)
