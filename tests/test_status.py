from tests.utils import (
    git_commit,
    git_tag,
    git_branch,
    git_checkout,
)


def test_status_tagged_head_on_trunk(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")

    stdout, stderr, exit_code = run_version_script(["status"])

    assert exit_code == 0
    assert (
        stdout
        == """Current branch:   master

Trunk branch:     1.0
Latest tag:       v1.0.0

Head tag:         v1.0.0
Head version:     1.0.0"""
    )
    assert stderr == ""


def test_status_untagged_head_on_trunk(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_commit("Second commit")

    stdout, stderr, exit_code = run_version_script(["status"])

    assert exit_code == 0
    assert (
        stdout
        == """Current branch:   master

Trunk branch:     1.0
Latest tag:       v1.0.0

Head is not tagged
Head version:     1.0.1"""
    )
    assert stderr == ""


def test_status_untagged_head_on_release_branch(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("release/1.0")
    git_checkout("release/1.0")
    git_commit("Release work")

    stdout, stderr, exit_code = run_version_script(["status"])

    assert exit_code == 0
    assert (
        stdout
        == """Current branch:   release/1.0

Release branch:   1.0
Latest tag:       v1.0.0

Head is not tagged
Head version:     1.0.1"""
    )
    assert stderr == ""


def test_status_untagged_head_on_feature_branch(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("feature/my-feature")
    git_checkout("feature/my-feature")
    git_commit("Feature work")

    stdout, stderr, exit_code = run_version_script(["status"])

    assert exit_code == 0
    assert (
        stdout
        == """Current branch:   feature/my-feature

Feature branch
Latest tag:       v1.0.0

Head is not tagged
Head version:     1.0.0-feature-my-feature"""
    )
    assert stderr == ""
