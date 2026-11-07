
import os
import subprocess
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

IGNORE = {
    ".git", ".venv", "venv", "node_modules",
    "__pycache__", "dist", "build"
}

SECRET_FILES = {
    ".env", ".env.local", "credentials.json",
    "secrets.json", "id_rsa", "id_ed25519"
}

def run_git(*args):
    return subprocess.run(
        ["git", *args],
        cwd=PROJECT_DIR,
        capture_output=True,
        text=True
    )

def get_changes():
    result = run_git("status", "--short")
    return result.stdout.strip()

def check_secrets(changes):
    for line in changes.splitlines():
        filename = line[3:].strip().strip('"')
        basename = os.path.basename(filename)

        if (
            basename in SECRET_FILES
            or basename.startswith(".env.")
            or basename.endswith((".pem", ".key", ".p12", ".pfx"))
        ):
            return True, filename

    return False, None

def push_to_github():
    changes = get_changes()

    if not changes:
        print("No changes detected.")
        return

    print("\n===== FILE CHANGES =====")
    print(changes)

    secret_found, filename = check_secrets(changes)

    if secret_found:
        print(f"SECURITY WARNING: Sensitive file detected: {filename}")
        print("Push cancelled.")
        return

    print("\nReview your changes before continuing.")

    diff = run_git("diff")
    staged_diff = run_git("diff", "--cached")

    print("\n===== UNSTAGED DIFF =====")
    print(diff.stdout[:5000])

    print("\n===== STAGED DIFF =====")
    print(staged_diff.stdout[:5000])

    confirmation = input(
        "\nApprove staging, committing and pushing? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":
        print("Push cancelled.")
        return

    # Fetch remote updates
    fetch = run_git("fetch")

    if fetch.returncode != 0:
        print("Fetch failed:", fetch.stderr)
        return

    branch = run_git("branch", "--show-current").stdout.strip()

    if not branch:
        print("No current Git branch.")
        return

    remote = run_git("remote", "get-url", "origin")

    if remote.returncode != 0:
        print("GitHub remote 'origin' is not configured.")
        return

    # Stop if remote has commits not present locally
    upstream = run_git(
        "rev-parse", "--abbrev-ref", "--symbolic-full-name",
        "@{u}"
    )

    if upstream.returncode == 0:
        behind = run_git(
            "rev-list", "--count",
            f"HEAD..@{{u}}"
        )

        if behind.returncode != 0 or int(behind.stdout.strip()) > 0:
            print("Remote has new commits. Sync safely before pushing.")
            return

    # Stage all non-ignored changes
    add = run_git("add", "-A")

    if add.returncode != 0:
        print("Staging failed:", add.stderr)
        return

    # Check staged files for secrets
    staged = run_git(
        "diff", "--cached", "--name-only"
    ).stdout.splitlines()

    for filename in staged:
        basename = os.path.basename(filename)

        if (
            basename in SECRET_FILES
            or basename.startswith(".env.")
            or basename.endswith((".pem", ".key", ".p12", ".pfx"))
        ):
            print("Sensitive file staged. Cancelling commit.")
            print("Unstage it manually before trying again.")
            return

    staged_diff = run_git("diff", "--cached")

    if not staged_diff.stdout.strip():
        print("Nothing to commit.")
        return

    print("\n===== FINAL STAGED CHANGES =====")
    print(staged_diff.stdout[:5000])

    final_confirmation = input(
        "\nConfirm these exact staged changes? (yes/no): "
    ).strip().lower()

    if final_confirmation != "yes":
        print("Commit cancelled. Changes remain staged.")
        return

    message = input(
        "\nEnter commit message (or press Enter for automatic): "
    ).strip()

    if not message:
        message = "update: sync project changes"

    commit = run_git("commit", "-m", message)

    if commit.returncode != 0:
        print("Commit failed:", commit.stderr)
        return

    # Push
    push = run_git("push")

    if push.returncode != 0:
        print("Push failed:", push.stderr)
        print("Your local commit has been preserved.")
        return

    print("\n===== GITHUB PUSH SUCCESS =====")
    print("Repository:", remote.stdout.strip())
    print("Branch:", branch)
    print("Commit:", message)
    print("Files committed:", len(staged))
    print("Status: SUCCESS")


class ChangeHandler(FileSystemEventHandler):
    def __init__(self):
        self.last_change = 0

    def on_any_event(self, event):
        if event.is_directory:
            return

        if any(part in IGNORE for part in event.src_path.split(os.sep)):
            return

        if ".git" in event.src_path.split(os.sep):
            return

        self.last_change = time.time()


if __name__ == "__main__":
    if run_git("rev-parse", "--is-inside-work-tree").returncode != 0:
        print("This folder is not a Git repository.")
        print("Run git init and configure your GitHub remote first.")
        raise SystemExit(1)

    print("GitHub Push Assistant Started")
    print("Watching project files...")
    print("Type PUSH to upload changes or EXIT to quit.")

    observer = Observer()
    handler = ChangeHandler()

    observer.schedule(handler, PROJECT_DIR, recursive=True)
    observer.start()

    try:
        while True:
            command = input("\nCommand: ").strip().upper()

            if command == "PUSH":
                push_to_github()

            elif command == "EXIT":
                break

            else:
                print("Available commands: PUSH, EXIT")

    except KeyboardInterrupt:
        pass

    finally:
        observer.stop()
        observer.join()
