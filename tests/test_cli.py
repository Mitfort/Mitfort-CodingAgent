import subprocess
import sys 


def test_cli_version():
    """Test the CLI version output."""
    from importlib.metadata import version

    # Arrange 
    expected_version = version("mitfort")

    # Act
    result = run_cli(["--version"])

    # Assert 
    assert result.returncode == 0
    assert f"Mitfort {expected_version}" == result.stdout.strip()
    assert result.stderr == ""

def test_cli_help():
    """Test the CLI help output."""
    # Act
    result = run_cli(["--help"])

    # Assert 
    assert result.returncode == 0
    assert "Mitfort CLI" in result.stdout
    assert "--model" in result.stdout
    assert "--version" in result.stdout
    assert result.stderr == ""

def test_cli_invalid_argument():
    """Test the CLI with an invalid argument."""

    # Arrange
    arg = "--invalid"

    # Act
    result = run_cli([arg])

    # Assert 
    assert result.returncode == 2  # argparse returns 2 for command line syntax errors
    assert "error" in result.stderr.lower()
    assert f"unrecognized arguments: {arg}" in result.stderr
    assert result.stdout == ""

def run_cli(args: list[str]) -> subprocess.CompletedProcess[str]:
    """Helper function to run the CLI with specified arguments."""

    return subprocess.run(
        [sys.executable, "-m", "mitfort"] + args,
        capture_output=True,
        text=True,
        timeout=5
    )