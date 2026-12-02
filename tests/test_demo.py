"""Tests of the demo plugin: files and hook scripts. Run: python3 -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(script, payload, **env):
    return subprocess.run([str(ROOT / "scripts" / script)], input=json.dumps(payload), text=True, capture_output=True,
                          env={**os.environ, **env}).returncode


def bash(cmd):
    return {"tool_name": "Bash", "tool_input": {"command": cmd}}


class Files(unittest.TestCase):
    def test_manifest_and_agents(self):
        m = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        self.assertEqual((m["name"], m["license"]), ("kohn-ensemble-core", "Apache-2.0"))
        self.assertEqual(sorted(p.stem for p in (ROOT / "agents").glob("*.md")), ["garfield", "kohn", "levi"])
        for f in ("LICENSE", "NOTICE", "PRIVACY.md", "docs/DEMO.md", "docs/FULL_EDITION.md", "docs/EVALUATION.md"):
            self.assertTrue((ROOT / f).is_file(), f)

    def test_evaluation_reports_unfavourable_results(self):
        text = (ROOT / "docs" / "EVALUATION.md").read_text()
        for needed in ("This edition was not evaluated", "not statistically significant", "**higher** for the team"):
            self.assertIn(needed, text)


@unittest.skipIf(sys.platform == "win32", "POSIX shell scripts")
class Hooks(unittest.TestCase):
    def test_guard(self):
        for cmd in ("sbatch job.sh", "git push origin main", "rm -rf build"):
            self.assertEqual(run("guard.sh", bash(cmd)), 2, cmd)
        for cmd in ("ls -la", "git status", "python3 a.py"):
            self.assertEqual(run("guard.sh", bash(cmd)), 0, cmd)
        self.assertEqual(run("guard.sh", {"tool_name": "Read", "tool_input": {"file_path": "/x/.env"}}), 2)
        self.assertEqual(run("guard.sh", bash("git push"), CLAUDE_PLUGIN_OPTION_SAFETY_GUARD="false"), 0)

    def test_solo_mode_is_per_session(self):
        with tempfile.TemporaryDirectory() as d:
            env = {"CLAUDE_PROJECT_DIR": d, "CLAUDE_PID": str(os.getpid())}
            call = {"tool_name": "Agent"}
            solo = [sys.executable, str(ROOT / "skills" / "solo-mode" / "solo_session.py")]
            self.assertEqual(run("solo-session.sh", call, **env), 0)
            subprocess.run(solo + ["on", "--agent", "levi"], env={**os.environ, **env}, check=True, capture_output=True)
            self.assertEqual(run("solo-session.sh", call, **env), 2)
            self.assertEqual(run("solo-session.sh", call, **{**env, "CLAUDE_PID": "999999"}), 0)
            subprocess.run(solo + ["off"], env={**os.environ, **env}, check=True, capture_output=True)
            self.assertEqual(run("solo-session.sh", call, **env), 0)


if __name__ == "__main__":
    unittest.main()
