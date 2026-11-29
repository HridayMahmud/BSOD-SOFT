"""Lightweight Phase 1 repository/documentation integrity checks."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TRACKER = ROOT / "docs" / "PHASE1_FOUNDATION_TRACKER.md"

def test_phase1_tracker_has_all_task_ids():
    content = TRACKER.read_text(encoding="utf-8")
    for task_id in range(1, 10):
        assert f"P1-{task_id:02d}" in content, f"Missing P1-{task_id:02d}"

def test_handoff_documents_exist_for_foundation_workpacks():
    for task_id in range(2, 8):
        path = ROOT / "docs" / "tasks" / f"P1-{task_id:02d}_"
        candidates = list(path.parent.glob(path.name + "*.md"))
        assert candidates, f"Missing handoff document for P1-{task_id:02d}"

def test_tracker_does_not_claim_scaffold_workpacks_complete():
    content = TRACKER.read_text(encoding="utf-8")
    for task_id in range(2, 8):
        row = next((line for line in content.splitlines() if f"P1-{task_id:02d}" in line), "")
        assert row, f"Missing tracker row P1-{task_id:02d}"
        assert "Handoff spec merged" in row, (
            f"P1-{task_id:02d} must not be misreported as implemented without evidence"
        )
