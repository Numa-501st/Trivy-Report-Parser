import json
from pathlib import Path

from parser.vulnerability_parser import (
    process_vulnerabilities
)
from utils.report_generator import (
    generate_json_report
)

# Find project root
project_root = Path(__file__).resolve().parent.parent

# Build path safely
report_file = (
    project_root
    / "sample-scans"
    / "trivy-report.json"
)

with report_file.open() as f:
    data = json.load(f)

results = process_vulnerabilities(data)

generate_json_report(
    results,
    project_root
    / "reports"
    / "vulnerability_report.json"
)

print("\nVulnerability Summary")
print("----------------------------------")

for severity, count in results[
    "severity_counts"
].items():

    print(
        f"{severity}: {count}"
    )

print("----------------------------------")

print(
    f"TOTAL: "
    f"{results['total']}"
)



