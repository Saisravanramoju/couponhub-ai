"""Write backend Cobertura coverage to the GitHub Actions job summary."""
import os
import sys
from pathlib import Path
from xml.etree import ElementTree

def main():
    reports = sorted(Path(sys.argv[1]).rglob("coverage.cobertura.xml"))
    if not reports:
        raise SystemExit("No Cobertura coverage report found; check the test collector.")
    lines = ["## Backend test coverage", "", "| Report | Line coverage | Branch coverage |", "| --- | ---: | ---: |"]
    for index, report in enumerate(reports, 1):
        root = ElementTree.parse(report).getroot()
        line_rate = float(root.attrib["line-rate"])
        branch_rate = float(root.attrib["branch-rate"])
        lines.append(f"| Report {index} | {line_rate:.2%} | {branch_rate:.2%} |")
    lines.extend(["", "Each report is shown independently; percentages are not averaged across reports.", "Coverage describes the executed backend tests, not Android or production traffic.", "Download the backend-coverage artifact for file-level details."])
    summary = "\n".join(lines) + "\n"
    print(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as output:
            output.write(summary)

if __name__ == "__main__":
    main()
