#!/usr/bin/env python3
import json
import os
import random
import subprocess
import sys
from datetime import datetime
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
ACTIVITY_FILE = REPO_DIR / "activity.json"

DEV_QUOTES = [
    "Code is like humor. When you have to explain it, it's bad. – Cory House",
    "First, solve the problem. Then, write the code. – John Johnson",
    "Experience is the name everyone gives to their mistakes. – Oscar Wilde",
    "Simplicity is prerequisite for reliability. – Edsger W. Dijkstra",
    "Make it work, make it right, make it fast. – Kent Beck",
    "Walking on water and developing software from a specification are easy if both are frozen. – Edward V. Berard",
    "The most important single aspect of software development is to be clear about what you are trying to build. – Bjarne Stroustrup",
    "Truth can only be found in one place: the code. – Robert C. Martin",
    "Any fool can write code that a computer can understand. Good programmers write code that humans can understand. – Martin Fowler",
    "Fix the cause, not the symptom. – Steve Maguire",
    "Optimism is an occupational hazard of programming: feedback is the treatment. – Kent Beck",
    "Premature optimization is the root of all evil. – Donald Knuth",
    "The function of good software is to make the complex appear to be simple. – Grady Booch",
    "Quality is not an act, it is a habit. – Aristotle",
    "Perfection is achieved not when there is nothing more to add, but rather when there is nothing more to take away. – Antoine de Saint-Exupéry"
]

def run_cmd(cmd, cwd=REPO_DIR):
    result = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"[ERROR] Command failed: {cmd}\nOutput: {result.stderr.strip() or result.stdout.strip()}")
    return result

def main():
    os.chdir(REPO_DIR)
    now = datetime.now()
    now_iso = now.isoformat()
    now_str = now.strftime("%Y-%m-%d %H:%M:%S")

    # Configure git author
    run_cmd('git config user.name "Eswar0108"')
    run_cmd('git config user.email "tejeswar3962@gmail.com"')

    # Pull latest changes before touching any files
    run_cmd("git fetch origin main")
    pull_res = run_cmd("git pull --rebase origin main")
    if pull_res.returncode != 0:
        print("[WARN] Rebase failed, attempting to reset to origin/main...")
        run_cmd("git rebase --abort")
        run_cmd("git reset --hard origin/main")

    # Load existing data
    data = {}
    if ACTIVITY_FILE.exists():
        try:
            with open(ACTIVITY_FILE, "r") as f:
                data = json.load(f)
        except Exception:
            data = {}

    count = data.get("total_pings", 0) + 1
    selected_quote = random.choice(DEV_QUOTES)

    data["last_synced_at"] = now_iso
    data["total_pings"] = count
    data["quote"] = selected_quote
    data["status"] = "active"

    with open(ACTIVITY_FILE, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")

    print(f"[{now_str}] Updated activity.json (Ping #{count})")

    # Stage activity.json & any script changes
    run_cmd("git add activity.json scripts/")

    # Commit
    commit_msg = f"chore(activity): automated engagement sync [{now.strftime('%Y-%m-%d')}]"
    commit_cmd = f'git commit -m "{commit_msg}" --author="Eswar0108 <tejeswar3962@gmail.com>"'
    commit_res = run_cmd(commit_cmd)

    if commit_res.returncode != 0 and "nothing to commit" in (commit_res.stdout + commit_res.stderr).lower():
        print("[INFO] Nothing to commit, repository already up to date.")
        return

    # Push
    push_res = run_cmd("git push origin main")
    if push_res.returncode == 0:
        print(f"[{now_str}] Successfully pushed engagement commit to Eswar0108/Eswar0108!")
    else:
        print(f"[{now_str}] Push failed.")
        sys.exit(1)

if __name__ == "__main__":
    main()
