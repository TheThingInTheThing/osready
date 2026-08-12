"""
tests/test_security_checks.py
-----------------------------
Tests for check_hardcoded_secrets, focused on the private-key boundary
markers added for issue #8 (PKCS#8, RSA, OpenSSH).
"""

from osready.checks.security_checks import check_hardcoded_secrets


def test_detects_pkcs8_private_key(tmp_path):
    (tmp_path / "key.pem").write_text(
        "-----BEGIN PRIVATE KEY-----\nMIIBVAIBADANBgkqhkiG9w0BAQEFAASCAT4=\n-----END PRIVATE KEY-----\n"
    )

    result = check_hardcoded_secrets(str(tmp_path))

    assert result.passed is False
    assert "Private key header" in result.message


def test_detects_rsa_private_key(tmp_path):
    (tmp_path / "id_rsa").write_text("-----BEGIN RSA PRIVATE KEY-----\nMIICWwIBAA==\n")

    result = check_hardcoded_secrets(str(tmp_path))

    assert result.passed is False
    assert "Private key header" in result.message


def test_detects_openssh_private_key(tmp_path):
    (tmp_path / "id_ed25519").write_text(
        "-----BEGIN OPENSSH PRIVATE KEY-----\nAAAA\n"
    )

    result = check_hardcoded_secrets(str(tmp_path))

    assert result.passed is False


def test_does_not_false_positive_on_plain_text(tmp_path):
    # A variable NAMED like a key but without the marker must stay clean.
    (tmp_path / "notes.md").write_text("private_key = 'some value' not a marker\n")

    result = check_hardcoded_secrets(str(tmp_path))

    assert result.passed is True
