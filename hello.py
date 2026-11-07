
import os
import time
import subprocess
from datetime import datetime

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
INTERVAL = 5  # 5 minutes

IGNORE = {
    ".git", ".venv", "venv", "node_modules",
    "__pycache__", "dist", "build"
}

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

    if status.returncode != 0 or not status.stdout.strip():
        return

    changes = status.stdout.strip().splitlines()

    print("\nChanges detected:", datetime.now())

    files = []
    for line in changes:
        path = line[3:].strip().strip('"')
        files.append(path)

    if any(is_secret(f) for f in files):
        print("Secret file detected. Push cancelled.")
        return

    print("\nChanged files:")
    for f in files:
        print("-", f)

    answer = input(
        "\nApprove commit and push? (yes/no): "
    ).strip().lower()

    if answer != "yes":
        print("Cancelled.")
        return

    branch = git("branch", "--show-current").stdout.strip()

    if not branch:
        print("No Git branch found.")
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
            print("Remote has new commits. Push cancelled.")
            return

    add = git("add", "-A")
    if add.returncode != 0:
        print("Staging failed.")
        return

    staged = git("diff", "--cached", "--name-only").stdout.splitlines()

    if not staged or any(is_secret(f) for f in staged):
        print("No safe files to commit or secret detected.")
        return

    print("\nFinal staged files:")
    for f in staged:
        print("-", f)

    confirm = input("Confirm commit and push? (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Cancelled. Changes remain staged.")
        return

    commit = git("commit", "-m", "update: automatic project sync")

    if commit.returncode != 0:
        print("Commit failed:", commit.stderr)
        return

    push = git("push")

    if push.returncode != 0:
        print("Push failed:", push.stderr)
        return

    print("\nSUCCESS: GitHub updated!")
    print("Branch:", branch)
    print("Files:", len(staged))


if __name__ == "__main__":

    if git("rev-parse", "--is-inside-work-tree").returncode != 0:
        print("Not a Git repository.")
        raise SystemExit(1)

    print("GitHub Auto Push Agent Started")
    print("Checking project every 5 minutes.")

    while True:
        try:
            auto_push()
        except Exception as error:
            print("Error:", error)

        print("\nNext check in 5 minutes...")
        time.sleep(INTERVAL)
