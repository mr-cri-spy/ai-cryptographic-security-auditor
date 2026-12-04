from pathlib import Path

from cryptoaudit.scanner import scan_path


ROOT = Path(__file__).resolve().parents[1]


def test_insecure_fixture_reports_expected_rules():
    findings = scan_path(ROOT / "examples" / "insecure_examples.py")
    rule_ids = {finding.rule_id for finding in findings}
    assert {"CRYPTO001", "CRYPTO002", "CRYPTO003", "CRYPTO004"} <= rule_ids


def test_secure_fixture_has_no_starter_rule_findings():
    findings = scan_path(ROOT / "examples" / "secure_examples.py")
    assert findings == []


def test_findings_include_line_evidence():
    findings = scan_path(ROOT / "examples" / "insecure_examples.py")
    assert findings
    assert all(item.line > 0 and item.evidence for item in findings)
