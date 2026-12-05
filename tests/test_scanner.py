from pathlib import Path

from cryptoaudit.scanner import scan_path

ROOT = Path(__file__).resolve().parents[1]


def test_insecure_fixture_reports_all_four_rules():
    findings = scan_path(ROOT / "examples" / "insecure_examples.py")
    assert {item.rule_id for item in findings} == {
        "CRYPTO001", "CRYPTO002", "CRYPTO003", "CRYPTO004"
    }


def test_secure_fixture_has_no_starter_rule_findings():
    assert scan_path(ROOT / "examples" / "secure_examples.py") == []


def test_findings_include_line_evidence_and_recommendations():
    findings = scan_path(ROOT / "examples" / "insecure_examples.py")
    assert len(findings) == 4
    assert all(item.line > 0 and item.evidence and item.recommendation for item in findings)


def test_md5_cache_identifier_is_flagged_as_potential_not_confirmed():
    path = ROOT / "examples" / "insecure_examples.py"
    findings = scan_path(path)
    md5 = next(item for item in findings if item.rule_id == "CRYPTO001")
    assert md5.status == "potential"
    assert "context" in md5.description
