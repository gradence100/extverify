"""Tests for extverify."""

import json
import sys
import os
import tempfile
import unittest
from unittest.mock import patch, MagicMock

# Add parent to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import extverify


class TestFetchJson(unittest.TestCase):
    """Test fetch_json with mocked HTTP."""

    @patch("urllib.request.urlopen")
    def test_success(self, mock_urlopen):
        mock_resp = MagicMock()
        mock_resp.read.return_value = b'{"name": "test-repo"}'
        mock_urlopen.return_value.__enter__.return_value = mock_resp
        result = extverify.fetch_json("https://api.github.com/")
        self.assertEqual(result, {"name": "test-repo"})

    @patch("urllib.request.urlopen")
    def test_http_error(self, mock_urlopen):
        import urllib.error
        mock_urlopen.side_effect = urllib.error.HTTPError(
            "https://api.github.com/", 404, "Not Found", {}, None
        )
        result = extverify.fetch_json("https://api.github.com/")
        self.assertIn("error", result)
        self.assertIn("HTTP 404", result["error"])


class TestCheckLicense(unittest.TestCase):
    """Test license checking."""

    def test_mit_license(self):
        data = {"license": {"spdx_id": "MIT"}}
        has, lic = extverify.check_repo_has_license(data)
        self.assertTrue(has)
        self.assertEqual(lic, "MIT")

    def test_no_license(self):
        data = {"license": None}
        has, lic = extverify.check_repo_has_license(data)
        self.assertFalse(has)
        self.assertIsNone(lic)

    def test_noassertion(self):
        data = {"license": {"spdx_id": "NOASSERTION"}}
        has, lic = extverify.check_repo_has_license(data)
        self.assertFalse(has)


class TestGenerateReport(unittest.TestCase):
    """Test report generation."""

    def test_empty_repos(self):
        report = extverify.generate_report([], "testuser")
        self.assertIn("External Repo Verification Report", report)
        self.assertIn("Total repos", report)
        self.assertIn("0", report)

    def test_with_starred_repo(self):
        repos = [
            {"name": "cool-project", "stargazers_count": 5,
             "description": "A cool project", "language": "Python",
             "pushed_at": "2026-06-01T00:00:00Z", "license": {"spdx_id": "MIT"}},
            {"name": "empty-project", "stargazers_count": 0,
             "description": None, "language": None,
             "pushed_at": "2026-05-01T00:00:00Z", "license": None},
        ]
        report = extverify.generate_report(repos, "testuser")
        self.assertIn("cool-project", report)
        self.assertIn("empty-project", report)
        self.assertIn("★5", report)

    def test_local_projects(self):
        repos = [{"name": "remote-only", "stargazers_count": 0,
                  "description": None, "language": None,
                  "pushed_at": "2026-06-01T00:00:00Z", "license": None}]
        report = extverify.generate_report(repos, "testuser",
                                           local_projects=["local-only", "also-local"])
        self.assertIn("local-only", report)
        self.assertIn("also-local", report)
        self.assertIn("Local Projects Not Found", report)


if __name__ == "__main__":
    unittest.main()
