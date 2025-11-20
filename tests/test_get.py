from tests.utils import (
    git_commit,
    git_tag,
    git_branch,
    git_checkout,
)


def test_get_tagged_head_on_trunk(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")

    stdout, stderr, exit_code = run_version_script(["get"])

    assert exit_code == 0
    assert stdout == "1.0.0"
    assert stderr == ""


def test_get_untagged_head_on_trunk_patch_increment(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_commit("Second commit")

    stdout, stderr, exit_code = run_version_script(["get"])

    assert exit_code == 0
    assert stdout == "1.0.1"
    assert stderr == ""


def test_get_untagged_head_on_release_branch_patch_increment(
    git_repo, run_version_script
):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("release/1.0")
    git_checkout("release/1.0")
    git_commit("Release branch commit")

    stdout, stderr, exit_code = run_version_script(["get"])

    assert exit_code == 0
    assert stdout == "1.0.1"
    assert stderr == ""


def test_get_untagged_head_on_feature_branch_prerelease(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("feature/my-feature")
    git_checkout("feature/my-feature")
    git_commit("Feature commit 1")
    git_commit("Feature commit 2")

    stdout, stderr, exit_code = run_version_script(["get"])

    assert exit_code == 0
    assert stdout == "1.0.0-feature-my-feature"
    assert stderr == ""


def test_get_untagged_head_on_feature_branch_long_name_hash_suffix(
    git_repo, run_version_script
):
    branch = "feature/this-is-a-very-long-feature-branch-name-that-exceeds-32-chars"
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch(branch)
    git_checkout(branch)
    git_commit("Feature commit")

    # Compute expected 8-char hash the same way the script does, using Python
    import hashlib

    # The script computes sha1 using `echo ${CURRENT_BRANCH} | sha1sum` which
    # includes a trailing newline, so include '\n' to match its behavior.
    hash8 = hashlib.sha1((branch + "\n").encode()).hexdigest()[:8]

    stdout, stderr, exit_code = run_version_script(["get"])

    assert exit_code == 0
    assert stderr == ""
    # The script truncates the sanitized branch name to 32 chars, so expect
    # the corresponding truncated identifier and the hash suffix.
    assert stdout == f"1.0.0-feature-this-is-a-very-long-feat-{hash8}"


def test_get_no_reachable_base_tag(git_repo, run_version_script):
    git_commit("Initial commit")

    stdout, stderr, exit_code = run_version_script(["get"])

    assert exit_code == 1
    assert "No reachable base version tags found in the repository" in stdout
    assert stderr == ""


def test_get_trunk_branch_env_override(git_repo, run_version_script):
    git_commit("Initial commit")
    git_branch("main")
    git_checkout("main")
    git_tag("v1.0.0")
    git_commit("Second commit")

    stdout, stderr, exit_code = run_version_script(
        ["get"], env_vars={"TRUNK_BRANCH": "main"}
    )

    assert exit_code == 0
    assert stdout == "1.0.1"
    assert stderr == ""


def test_get_unstable_prefix_override(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("feature/my-feature")
    git_checkout("feature/my-feature")
    git_commit("Feature commit")

    stdout, stderr, exit_code = run_version_script(
        ["get"], env_vars={"UNSTABLE_PREFIX": "+"}
    )

    assert exit_code == 0
    assert stdout == "1.0.0+feature-my-feature"
    assert stderr == ""


def test_get_unstable_separator_override(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("feature/my_feature")
    git_checkout("feature/my_feature")
    git_commit("Feature commit")

    stdout, stderr, exit_code = run_version_script(
        ["get"], env_vars={"UNSTABLE_SEPARATOR": "."}
    )

    assert exit_code == 0
    assert stdout == "1.0.0-feature.my.feature"
    assert stderr == ""


def test_get_unstable_suffix_override(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("feature/my-feature")
    git_checkout("feature/my-feature")
    git_commit("Feature commit")

    stdout, stderr, exit_code = run_version_script(
        ["get"], env_vars={"UNSTABLE_SUFFIX": "-SNAPSHOT"}
    )

    assert exit_code == 0
    assert stdout == "1.0.0-feature-my-feature-SNAPSHOT"
    assert stderr == ""
