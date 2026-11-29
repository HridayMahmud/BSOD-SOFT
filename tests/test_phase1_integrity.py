"""Tests for repository Phase 1 guardrails."""
import unittest
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("integrity", ROOT / "scripts" / "phase1_integrity.py")
integrity = importlib.util.module_from_spec(spec)
spec.loader.exec_module(integrity)

class Phase1IntegrityTests(unittest.TestCase):
    def test_tracker_has_task_ids(self):
        integrity.test_phase1_tracker_has_all_task_ids()

    def test_handoff_files_exist(self):
        integrity.test_handoff_documents_exist_for_foundation_workpacks()

    def test_tracker_status_is_truthful(self):
        integrity.test_tracker_does_not_claim_scaffold_workpacks_complete()

if __name__ == "__main__":
    unittest.main()
