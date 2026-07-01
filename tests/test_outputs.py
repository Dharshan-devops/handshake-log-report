import json
from pathlib import Path


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_valid_json():
    """The report is valid JSON."""
    path = Path("/app/report.json")
    assert path.stat().st_size > 0, "report.json is empty"
    
    with open(path) as f:
        data = json.load(f)
    
    assert isinstance(data, dict), "report.json must be a JSON object"


def test_report_has_required_keys():
    """The report contains all required fields."""
    with open("/app/report.json") as f:
        data = json.load(f)
    
    required_keys = {"total_requests", "unique_ips", "top_path"}
    assert required_keys.issubset(data.keys()), f"Missing keys: {required_keys - set(data.keys())}"


def test_report_values_correct():
    """The report values match the actual log data."""
    # Read and parse the access log
    import re
    from collections import Counter
    
    paths = Counter()
    ips = set()
    total = 0
    
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    
    # Read the report
    with open("/app/report.json") as f:
        report = json.load(f)
    
    # Verify values
    assert report["total_requests"] == total, f"Expected {total} requests, got {report['total_requests']}"
    assert report["unique_ips"] == len(ips), f"Expected {len(ips)} unique IPs, got {report['unique_ips']}"
    assert report["top_path"] == paths.most_common(1)[0][0], f"Expected top path {paths.most_common(1)[0][0]}, got {report['top_path']}"
