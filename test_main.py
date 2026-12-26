"""Verify the program prints exactly one non-empty line."""

import subprocess
import sys
from pathlib import Path


def test_output_is_one_non_empty_line() -> None:
    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("main.py"))],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    lines = result.stdout.splitlines()
    assert len(lines) == 1
    assert lines[0].strip()
    assert len(lines[0]) < 160


if __name__ == "__main__":
    test_output_is_one_non_empty_line()
    print("ok")
