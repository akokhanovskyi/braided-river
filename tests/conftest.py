import pytest
import shutil
import subprocess
import os


@pytest.fixture
def git_repo(tmp_path):
    """
    Fixture to create a temporary Git repository for testing.
    Initializes a Git repo, configures user, and cleans it up afterwards.
    """
    repo_path = tmp_path / "test_repo"
    repo_path.mkdir()
    original_cwd = os.getcwd()
    os.chdir(repo_path)

    # Initialize repo and ensure master branch exists
    subprocess.run(["git", "init"], check=True)
    subprocess.run(["git", "checkout", "-b", "master"], check=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], check=True)
    subprocess.run(["git", "config", "user.name", "Test User"], check=True)

    # Make the 'version' script available in the test repo
    shutil.copy(os.path.join(original_cwd, "version"), repo_path / "version")
    subprocess.run(["chmod", "+x", str(repo_path / "version")], check=True)

    yield repo_path

    os.chdir(original_cwd)
    shutil.rmtree(repo_path)


@pytest.fixture
def run_version_script(git_repo):
    """
    Fixture to run the ./version script with given arguments and environment variables.
    Returns stdout, stderr, and exit code.
    """

    def _runner(command_args, env_vars=None):
        cmd = [str(git_repo / "version")] + command_args
        full_env = os.environ.copy()
        if env_vars:
            full_env.update(env_vars)

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False,
            env=full_env,
            cwd=str(git_repo),
        )
        return result.stdout.strip(), result.stderr.strip(), result.returncode

    return _runner
