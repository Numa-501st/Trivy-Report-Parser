# 🛡️ Trivy Report Parser

A lightweight Python tool that parses Trivy vulnerability scan results and generates structured security reports.

---

## ✨ Features

* 🔍 Parses Trivy JSON scan outputs
* 🚨 Groups vulnerabilities by severity
* 📊 Calculates severity percentages
* 📈 Generates vulnerability summaries
* 📄 Produces JSON reports with timestamps
* 🛡️ Handles missing or unexpected vulnerability data gracefully

---

## 📂 Project Structure

```text
trivy-report-parser/
│
├── reports/
│   └── vulnerability_report.json
│
├── sample-scans/
│   └── trivy-report.json
│
├── src/
│   ├── trivy_parser.py
│   │
│   ├── parser/
│   │   └── vulnerability_parser.py
│   │
│   └── utils/
│       └── report_generator.py
│
├── README.md
└── requirements.txt
```

---

## 🚀 Usage

Generate a Trivy JSON report:

```bash
trivy image nginx:latest \
--format json \
-o sample-scans/trivy-report.json
```

Run the parser:

```bash
python3 src/trivy_parser.py
```

Example output:

```text
Vulnerability Summary
----------------------------------
CRITICAL: 2
HIGH: 36
MEDIUM: 81
LOW: 123
UNKNOWN: 61
----------------------------------
TOTAL: 303

Report generated and saved to reports directory
```

---

## 📋 Example Report

```json
{
    "generated_at": "2026-06-24 19:42:15",
    "results": {
        "total": 303,
        "severity_counts": {
            "CRITICAL": 2,
            "HIGH": 36,
            "MEDIUM": 81,
            "LOW": 123,
            "UNKNOWN": 61
        },
        "severity_percentages": {
            "CRITICAL": 0.66,
            "HIGH": 11.88,
            "MEDIUM": 26.73,
            "LOW": 40.59,
            "UNKNOWN": 20.13
        }
    }
}
```

---

## 🔎 Processing Performed

The parser currently performs:

* Vulnerability extraction from Trivy scan results
* Severity classification
* Vulnerability counting
* Percentage calculations
* JSON report generation
* Timestamped reporting

---

## 🛠️ Technologies

* Python 3
* pathlib
* json
* datetime
* Trivy

---

## 🚀 Future Improvements

Potential future enhancements for the project include:

* Generate Markdown and HTML reports
* Add CVE-specific reporting and prioritisation
* Include remediation recommendations
* Add filtering by severity level
* Generate trend reports across multiple scans
* Integrate with GitHub Actions pipelines
* Support Slack or webhook notifications
* Build a lightweight web dashboard
* Export reports in CSV format
* Add unit tests for parser logic

These improvements would move turn the tool to a more enterprise-grade vulnerability management and reporting solution.
