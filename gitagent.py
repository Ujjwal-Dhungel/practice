
import os
import time
import subprocess
from datetime import datetime

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
INTERVAL = 300  # 5 minutes

SECRET_FILES = {
    ".env", ".env.local", "credentials.json",
    "secrets.json", "id_rsa", "id_ed25519"
}

def git(*args):
    return subprocess.run(
        ["git", *args],
        cwd=PROJECT_DIR,
        capture_output=True,
        text=True
    )

def is_secret(path):
    name = os.path.basename(path)
    return (
        name in SECRET_FILES
        or name.startswith(".env.")
        or name.endswith((".pem", ".key", ".p12", ".pfx"))
    )

def auto_push():
    status = git("status", "--short")

    if status.returncode != 0:
        print("Git status failed:", status.stderr)
        return

    if not status.stdout.strip():
        print("No changes found.")
        return

    print("\nChanges detected:", datetime.now())

    files = []
    for line in status.stdout.splitlines():
        path = line[3:].strip().strip('"')
        files.append(path)

    if any(is_secret(f) for f in files):
        print("Secret file detected. Skipping push.")
        return

    branch = git("branch", "--show-current").stdout.strip()

    if not branch:
        print("No current branch.")
        return

    remote = git("remote", "get-url", "origin")

    if remote.returncode != 0:
        print("GitHub remote not configured.")
        return

    fetch = git("fetch")

    if fetch.returncode != 0:
        print("Fetch failed:", fetch.stderr)
        return

    upstream = git(
        "rev-parse", "--abbrev-ref",
        "--symbolic-full-name", "@{u}"
    )

    if upstream.returncode == 0:
        behind = git("rev-list", "--count", f"HEAD..@{{u}}")

        if behind.returncode != 0 or int(behind.stdout.strip()) > 0:
            print("Remote changes detected. Skipping push.")
            return

    add = git("add", "-A")

    if add.returncode != 0:
        print("Staging failed:", add.stderr)
        return

    staged = git("diff", "--cached", "--name-only").stdout.splitlines()

    if not staged:
        print("Nothing to commit.")
        return

    if any(is_secret(f) for f in staged):
        print("Secret file staged. Skipping commit.")
        return

    commit = git(
        "commit",
        "-m",
        f"auto: project sync {datetime.now():%Y-%m-%d %H:%M}"
    )

    if commit.returncode != 0:
        print("Commit failed:", commit.stderr)
        return

    push = git("push")

    if push.returncode != 0:
        print("Push failed:", push.stderr)
        print("Local commit preserved.")
        return

    print("\nGITHUB PUSH SUCCESS")
    print("Branch:", branch)
    print("Files:", len(staged))
    print("Repository:", remote.stdout.strip())


if __name__ == "__main__":

    if git("rev-parse", "--is-inside-work-tree").returncode != 0:
        print("Not a Git repository.")
        raise SystemExit(1)

    print("GitHub Auto Push Agent Started")
    print("Automatic synchronization every 5 minutes.")

    while True:
        try:
            auto_push()
        except Exception as error:
            print("Error:", error)

        print("Next check in 5 minutes...")
        time.sleep(INTERVAL)
