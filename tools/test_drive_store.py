"""Round-trip tests against a temporary folder standing in for Drive.

Run: python -m unittest discover -s tools -p "test_drive_store.py"
"""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import drive_store


class DriveStoreTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "repo"
        drive = Path(temp.name) / "drive"
        (self.repo / "film").mkdir(parents=True)
        drive.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=self.repo, check=True)
        self.video = self.repo / "film" / "cut.mp4"
        self.video.write_bytes(b"frames")
        (self.repo / "film" / "script.py").write_text("print()")
        self.stored = drive / drive_store.STORE_FOLDER / "film" / "cut.mp4"
        for patcher in (mock.patch.object(drive_store, "REPO", self.repo),
                        mock.patch.dict(os.environ, {"PROJECT_DRIVE_DIR": str(drive)}),
                        mock.patch.object(drive_store, "MIN_FREE_BYTES", 0)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_push_stores_only_heavy_files(self):
        drive_store.push([])
        self.assertEqual(list(drive_store.load_manifest()), ["film/cut.mp4"])
        self.assertEqual(self.stored.read_bytes(), b"frames")

    def test_prune_without_cloud_check_deletes_nothing(self):
        drive_store.push([])
        drive_store.prune(["."], cloud_verified=False)
        self.assertTrue(self.video.exists())

    def test_pruned_file_can_be_fetched_back(self):
        drive_store.push([])
        drive_store.prune(["film"], cloud_verified=True)
        self.assertFalse(self.video.exists())
        drive_store.fetch(["film/cut.mp4"])
        self.assertEqual(self.video.read_bytes(), b"frames")

    def test_prune_keeps_a_file_changed_since_push(self):
        drive_store.push([])
        self.video.write_bytes(b"edited")
        drive_store.prune(["."], cloud_verified=True)
        self.assertEqual(self.video.read_bytes(), b"edited")

    def test_fetch_rejects_a_corrupt_drive_copy(self):
        drive_store.push([])
        self.video.unlink()
        self.stored.write_bytes(b"broken")
        with self.assertRaises(SystemExit):
            drive_store.fetch(["."])
        self.assertFalse(self.video.exists())


if __name__ == "__main__":
    unittest.main()
