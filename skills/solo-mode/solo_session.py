#!/usr/bin/env python3
"""Solo mode inside the current Claude Code session (used by the plugin editions; works in a repository too).

    python3 solo_session.py on --agent hopper   # from the next step, this session cannot consult other agents
    python3 solo_session.py off                 # consultations allowed again, at once
    python3 solo_session.py status

Writes <project>/.claude/solo-sessions/<CLAUDE_PID>. A PreToolUse hook on the Agent tool (shipped with the plugin,
or in the project's .claude/settings.json) blocks consultations while that file exists for the running session.
Other sessions are not affected. The folder carries its own .gitignore, so the flags are never committed.
Standard library only.
"""
import argparse, json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

AGENTS_DIR = Path(__file__).resolve().parents[2] / "agents"     # <plugin root>/agents when shipped in a plugin


def project_root():
    if os.environ.get("CLAUDE_PROJECT_DIR"):
        return Path(os.environ["CLAUDE_PROJECT_DIR"])
    try:
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
        return Path(top)
    except (OSError, subprocess.CalledProcessError):
        return Path.cwd()


def session_pid():
    pid = os.environ.get("CLAUDE_PID")
    if not pid:
        raise SystemExit("CLAUDE_PID is not set: solo mode works only from inside a Claude Code session")
    return pid


def alive(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except (ProcessLookupError, ValueError):
        return False
    except PermissionError:
        return True


def agents(agents_dir):
    return sorted(p.stem for p in Path(agents_dir).glob("*.md"))


def turn_on(root, agent, agents_dir):
    known = agents(agents_dir)
    if known and agent not in known:
        raise SystemExit(f"unknown agent '{agent}'. Available: {', '.join(known)}")
    d = root / ".claude" / "solo-sessions"
    d.mkdir(parents=True, exist_ok=True)
    (d / ".gitignore").write_text("*\n")
    for f in d.iterdir():                                  # flags of sessions that have ended
        if f.name.isdigit() and not alive(f.name):
            f.unlink()
    pid = session_pid()
    (d / pid).write_text(json.dumps({"agent": agent, "since": datetime.now(timezone.utc).isoformat(timespec="seconds")}) + "\n")
    print(f"Solo mode ON in this session (from the next step): {agent}, no consultations. "
          "Change the model with /model. Other sessions are not affected.")


def turn_off(root):
    f = root / ".claude" / "solo-sessions" / os.environ.get("CLAUDE_PID", "-")
    if f.exists():
        f.unlink()
        print("Solo mode OFF in this session: consultations are allowed again, from the next step.")
    else:
        print("Solo mode was not on in this session.")


def status(root):
    f = root / ".claude" / "solo-sessions" / os.environ.get("CLAUDE_PID", "-")
    print(f"This session: solo mode ON ({json.loads(f.read_text())['agent']}), no consultations." if f.exists()
          else "This session: whole team.")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("action", choices=["on", "off", "status"])
    ap.add_argument("--agent", default="kohn")
    ap.add_argument("--root", help="project folder (default: CLAUDE_PROJECT_DIR, else the git top level, else here)")
    ap.add_argument("--agents-dir", default=str(AGENTS_DIR))
    a = ap.parse_args(argv)
    root = Path(a.root) if a.root else project_root()
    {"on": lambda: turn_on(root, a.agent, a.agents_dir), "off": lambda: turn_off(root), "status": lambda: status(root)}[a.action]()
    return 0


if __name__ == "__main__":
    sys.exit(main())
