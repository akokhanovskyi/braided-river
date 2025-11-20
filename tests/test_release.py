from tests.utils import (
    git_commit,
    git_tag,
    git_branch,
    git_checkout,
    get_all_tags,
    prepare_remote,
)


def test_release_create_branch_and_next_minor_tag(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_commit("Work commit")
    git_tag("v1.0.1")

    stdout, stderr, exit_code = run_version_script(["release"])

    assert exit_code == 0
    assert (
        stdout
        == """Releasing 1.0 as branch release/1.0
Switching trunk to track next version v1.1.0"""
    )
    # Next minor tag v1.1.0 should be created
    tags = get_all_tags()
    assert "v1.1.0" in tags
    assert stderr == ""


def test_release_not_on_trunk_fails(git_repo, run_version_script):
    git_commit("Initial commit")
    git_branch("feature/x")
    git_checkout("feature/x")

    stdout, stderr, exit_code = run_version_script(["release"])

    assert exit_code == 1
    assert stdout == "HEAD is not on the trunk branch"
    assert stderr == ""


def test_release_untagged_head_on_trunk_fails(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_commit("Work commit without tag")

    stdout, stderr, exit_code = run_version_script(["release"])

    assert exit_code == 1
    assert (
        stdout
        == "HEAD is not version tagged: likely a broken revision, cautiously backing off"
    )
    assert stderr == ""


def test_release_no_revisions_since_base_tag(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")

    stdout, stderr, exit_code = run_version_script(["release"])

    assert exit_code == 1
    assert stdout == "No revisions since v1.0.0: nothing to release"
    assert stderr == ""


def test_release_push_creates_and_pushes_branch_and_tag(git_repo, run_version_script):
    prepare_remote(git_repo)
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_commit("Work commit")
    git_tag("v1.0.1")

    stdout, stderr, exit_code = run_version_script(["--push", "release"])

    assert exit_code == 0
    assert (
        stdout
        == """Releasing 1.0 as branch release/1.0
Pushing branch release/1.0 to origin
Switching trunk to track next version v1.1.0
Pushing tag v1.1.0 to origin"""
    )
