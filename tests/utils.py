import subprocess


def git_commit(message="Test commit"):
    # Create an empty commit to avoid needing files in the repo
    subprocess.run(["git", "commit", "--allow-empty", "-m", message], check=True)


def git_tag(tag_name, message=None):
    if message is None:
        message = f"Tag {tag_name}"
    subprocess.run(["git", "tag", "-a", tag_name, "-m", message], check=True)


def git_branch(branch_name):
    subprocess.run(["git", "branch", branch_name], check=True)


def git_checkout(branch_name):
    subprocess.run(["git", "checkout", branch_name], check=True)


def get_current_head_tag():
    result = subprocess.run(
        ["git", "describe", "--tags", "--exact-match", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else None


def get_all_tags():
    result = subprocess.run(["git", "tag"], capture_output=True, text=True, check=True)
    out = result.stdout.strip()
    return out.splitlines() if out else []


def prepare_remote(git_repo):
    remote_path = git_repo / "remote.git"
    subprocess.run(["git", "init", "--bare", str(remote_path)], check=True)

    subprocess.run(["git", "remote", "add", "origin", str(remote_path)], check=True)
