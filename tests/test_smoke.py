"""Smoke tests for the project test suite."""

from mcp_sidecar_tools.cli import main


def test_test_suite_is_configured() -> None:
    """Verify pytest can collect and run project tests."""
    assert True


def test_cli_accepts_prompt(capsys) -> None:
    """Verify the CLI accepts a prompt argument."""
    exit_code = main(["PROMPT-001"])

    captured = capsys.readouterr()

    assert exit_code == 0
    assert "Hello from Mcp Sidecar Tools." in captured.out
