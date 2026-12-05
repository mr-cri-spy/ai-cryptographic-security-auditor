"""Execute every synthetic benchmark case against the deterministic scanner."""
import json
from pathlib import Path

from cryptoaudit.scanner import scan_file

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "benchmarks" / "cases" / "starter_cases.json"


def test_all_ten_starter_benchmark_cases_match_expected_rule_presence(tmp_path):
    payload = json.loads(CASES.read_text(encoding="utf-8"))
    cases = payload["cases"]
    assert len(cases) == 10
    assert len({case["id"] for case in cases}) == 10

    outcomes = []
    for case in cases:
        source = case["snippet"].replace("\\n", "\n")
        sample = tmp_path / f"{case['id']}.py"
        sample.write_text(source, encoding="utf-8")
        findings = scan_file(sample, tmp_path)
        detected = {finding.rule_id for finding in findings}
        expected = case["scanner_rule"]
        outcomes.append((case["id"], expected is None or expected in detected))
    failures = [case_id for case_id, passed in outcomes if not passed]
    assert not failures, f"Benchmark cases missing expected rule: {failures}"
