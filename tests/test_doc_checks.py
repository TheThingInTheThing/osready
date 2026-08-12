"""
tests/test_doc_checks.py
---------------------------
Tests for check_readme_exists. Follows the same tiny-pattern as
test_git_checks.py: use tmp_path to build a small fake repo, run the
check, and assert on the CheckResult it returns.
"""

import os

from osready.checks.doc_checks import README_NAMES, check_readme_exists


def test_passes_when_any_known_readme_name_present(tmp_path):
    # Every name in README_NAMES should be accepted in the repo top level.
    for filename in README_NAMES:
        (tmp_path / filename).touch()

    result = check_readme_exists(str(tmp_path))

    assert result.passed is True
    assert result.name == "README present"
    assert "Found" in result.message


def test_passes_when_one_readme_present(tmp_path):
    (tmp_path / "README.md").write_text("# My Project")

    result = check_readme_exists(str(tmp_path))

    assert result.passed is True
    assert result.message == "Found README.md."


def test_fails_when_no_readme_present(tmp_path):
    # A completely empty repo has no README.
    result = check_readme_exists(str(tmp_path))

    assert result.passed is False
    assert "No README file found" in result.message


def test_ignores_readme_in_nested_directories(tmp_path):
    # A README in a subdirectory must not satisfy the top-level check.
    nested = tmp_path / "src"
    nested.mkdir()
    (nested / "README.md").write_text("nested")

    result = check_readme_exists(str(tmp_path))

    assert result.passed is False


def test_ignores_readme_unmarked_directory(tmp_path):
    # Only real files count; a directory literally named "README.md" is skipped.
    (tmp_path / "README.md").mkdir()

    result = check_readme_exists(str(tmp_path))

    assert result.passed is False
    assert os.path.exists(tmp_path / "README.md")  # sanity: fixture is a dir
