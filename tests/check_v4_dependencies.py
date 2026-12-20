"""Offline checks for the V4 download and validation pipeline."""

import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import prepare_boss_v4 as prep


class Dependencies(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def test_verify_before_write_and_reuse(self):
        target = self.folder / "dep.jar"
        digest = hashlib.sha256(b"good").hexdigest()
        with self.assertRaisesRegex(ValueError, "sha256 mismatch"):
            prep.install(target, "sha256", digest, lambda: b"bad")
        self.assertFalse(target.exists())
        download = Mock(return_value=b"good")
        prep.install(target, "sha256", digest, download)
        prep.install(target, "sha256", digest, download)
        target.write_bytes(b"other")
        with self.assertRaisesRegex(ValueError, "sha256 mismatch"):
            prep.install(target, "sha256", digest, download)
        self.assertEqual(target.read_bytes(), b"other")
        download.assert_called_once()

    @patch.object(prep, "fetch")
    def test_exact_resource_pack(self, fetch):
        files = [
            {"url": "https://cdn.modrinth.com/" + name, "hashes": {"sha512": name}}
            for name in ("other", "wanted")
        ]
        fetch.side_effect = [json.dumps({"files": files}), b"pack", json.dumps({"files": files})]
        self.assertEqual(prep.modrinth({"sha512": "wanted"}), b"pack")
        fetch.assert_called_with(files[1]["url"], "cdn.modrinth.com")
        with self.assertRaisesRegex(ValueError, "No matching file"):
            prep.modrinth({"sha512": "absent"})

    def test_reject_unexpected_downloads(self):
        for url in ("http://cdn.modrinth.com/file", "https://cdn.modrinth.com.example.org/file"):
            with self.assertRaisesRegex(ValueError, "Unexpected download host"):
                prep.fetch(url, "cdn.modrinth.com")

    def test_bundle_hashes_and_flat_paths(self):
        bundle = self.folder / "server.jar"
        for corrupt in (False, True):
            with ZipFile(bundle, "w") as archive:
                for group in ("versions", "libraries"):
                    data = group.encode()
                    digest = hashlib.sha256(data).hexdigest()
                    archive.writestr(f"META-INF/{group}.list", f"{digest}\tid\tnested/name.jar\n")
                    archive.writestr(
                        f"META-INF/{group}/nested/name.jar",
                        b"bad" if corrupt and group == "libraries" else data,
                    )
            if corrupt:
                with self.assertRaisesRegex(ValueError, "sha256 mismatch"):
                    prep.classpath(bundle, self.folder / "bad")
            else:
                paths = list(map(Path, prep.classpath(bundle, self.folder).split(os.pathsep)))
                self.assertEqual(paths, [self.folder / "0.jar", self.folder / "1.jar"])
                self.assertEqual([path.read_bytes() for path in paths], [b"versions", b"libraries"])

    @patch.object(prep, "fetch")
    def test_server_metadata_and_hash_chain(self, fetch):
        server = b"fake vanilla jar"
        meta = json.dumps(
            {
                "downloads": {
                    "server": {
                        "url": "https://piston-data.mojang.com/server.jar",
                        "sha1": hashlib.sha1(server).hexdigest(),
                    }
                }
            }
        ).encode()
        versions = json.dumps(
            {
                "versions": [
                    {
                        "id": prep.VERSION,
                        "url": "https://piston-meta.mojang.com/version.json",
                        "sha1": hashlib.sha1(meta).hexdigest(),
                    }
                ]
            }
        )
        paper = b"fake paper jar"
        info = json.dumps(
            {
                "downloads": {
                    "server:default": {
                        "checksums": {"sha256": hashlib.sha256(paper).hexdigest()},
                        "url": "https://fill-data.papermc.io/paper.jar",
                    }
                }
            }
        )
        fetch.side_effect = [versions, meta, server, info, paper, versions, b"invalid metadata"]
        with patch.object(prep, "CACHE", self.folder), patch("builtins.print"):
            self.assertEqual(prep.server_bundle().read_bytes(), server)
            prep.paper()
            self.assertEqual((self.folder / "paper-26.3-220.jar").read_bytes(), paper)
            with self.assertRaisesRegex(ValueError, "sha1 mismatch"):
                prep.server_bundle()

    @patch.object(sys, "argv", ["prepare_boss_v4.py"])
    @patch.object(prep, "commands")
    @patch.object(prep, "paper", side_effect=OSError("no Paper"))
    @patch.object(prep, "check_pack")
    @patch.object(prep, "resources", side_effect=ValueError("missing RP"))
    def test_fallback_keeps_failures(self, resources, check_pack, paper, commands):
        with self.assertRaises(SystemExit) as error:
            prep.main()
        self.assertIn("missing RP", str(error.exception))
        self.assertIn("no Paper", str(error.exception))
        check_pack.assert_called_once_with(True)
        commands.assert_called_once_with(True)

    @patch.object(sys, "argv", ["prepare_boss_v4.py", "--local"])
    @patch.object(prep, "commands")
    @patch.object(prep, "paper")
    @patch.object(prep, "check_pack", side_effect=OSError("build failed"))
    @patch.object(prep, "resources")
    def test_no_stale_zip_after_failed_build(self, resources, check_pack, paper, commands):
        with self.assertRaisesRegex(SystemExit, "build failed"):
            prep.main()
        resources.assert_not_called()
        commands.assert_not_called()
        paper.assert_called_once()


if __name__ == "__main__":
    unittest.main()
