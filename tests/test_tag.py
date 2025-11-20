from tests.utils import (
    git_commit,
    git_tag,
    git_branch,
    git_checkout,
    get_current_head_tag,
    get_all_tags,
    prepare_remote,
)


def test_tag_untagged_head_on_trunk(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_commit("Second commit")  # Untagged HEAD

    stdout, stderr, exit_code = run_version_script(["tag"])

    assert exit_code == 0
    assert stdout == "Tagging HEAD with v1.0.1"
    assert stderr == ""
    assert get_current_head_tag() == "v1.0.1"


def test_tag_untagged_head_on_release_branch(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("release/1.0")
    git_checkout("release/1.0")
    git_commit("Release commit")

    stdout, stderr, exit_code = run_version_script(["tag"])

    assert exit_code == 0
    assert stdout == "Tagging HEAD with v1.0.1"
    assert stderr == ""
    assert get_current_head_tag() == "v1.0.1"


def test_tag_already_tagged_head(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")

    stdout, stderr, exit_code = run_version_script(["tag"])

    assert exit_code == 0
    assert stdout == "HEAD is already tagged"
    assert stderr == ""
    assert get_current_head_tag() == "v1.0.0"
    assert len(get_all_tags()) == 1


def test_tag_on_feature_branch_does_nothing(git_repo, run_version_script):
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_branch("feature/my-feature")
    git_checkout("feature/my-feature")
    git_commit("Feature work")

    stdout, stderr, exit_code = run_version_script(["tag"])

    assert exit_code == 0
    assert stdout == "HEAD is not on the trunk or release branch: not going to tag"
    assert stderr == ""
    assert len(get_all_tags()) == 1


def test_tag_push_on_trunk_creates_and_pushes_tag(git_repo, run_version_script):
    prepare_remote(git_repo)
    git_commit("Initial commit")
    git_tag("v1.0.0")
    git_commit("Second commit")

    stdout, stderr, exit_code = run_version_script(["--push", "tag"])

    assert exit_code == 0
    assert stdout == "Tagging HEAD with v1.0.1\nPushing tag v1.0.1 to origin"


def test_tag_no_reachable_base_tag(git_repo, run_version_script):
    git_commit("Initial commit")

    stdout, stderr, exit_code = run_version_script(["tag"])

    assert exit_code == 1
    assert stdout == "No reachable base version tags found in the repository"
    assert stderr == ""
