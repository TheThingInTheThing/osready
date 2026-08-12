"""
tests/test_test_checks.py
---------------------------
Tests for check_tests_exist's pytest-signal recognition. Follows the same
tiny tmp_path pattern as test_git_checks.py / test_doc_checks.py.
"""

from osready.checks.test_checks import check_tests_exist


def test_passes_with_pytest_ini(tmp_path):
    (tmp_path / "pytest.ini").write_text("[pytest]\n")

    result = check_tests_exist(str(tmp_path))

    assert result.passed is True


def test_passes_with_pytest_ini_options_in_pyproject(tmp_path):
    (tmp_path / "pyproject.toml").write_text(
        "[tool.pytest.ini_options]\naddopts = \"--strict\"\n"
    )

    result = check_tests_exist(str(tmp_path))

    assert result.passed is True
    assert "[tool.pytest.ini_options]" in result.message


def test_bare_pyproject_without_pytest_is_not_a_signal(tmp_path):
    (tmp_path / "pyproject.toml").write_text("[project]\nname = \"x\"\n")

    result = check_tests_exist(str(tmp_path))

    assert result.passed is False


def test_fails_when_nothing_test_like_present(tmp_path):
    (tmp_path / "README.md").write_text("# x")

    result = check_tests_exist(str(tmp_path))

    assert result.passed is False
