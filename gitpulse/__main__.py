import argparse
import json
from dataclasses import asdict
from pathlib import Path

from .analyzers import ANALYZERS
from .core import SEVERITY_ORDER


def run(root: Path):
    findings = [f for analyze in ANALYZERS for f in analyze(root)]
    return sorted(findings, key=lambda f: (SEVERITY_ORDER[f.severity], f.file, f.line))


def main():
    parser = argparse.ArgumentParser(prog="gitpulse", description="Check repository health.")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--json", metavar="FILE", help="also save the report as JSON")
    args = parser.parse_args()
    root = Path(args.path)
    if not root.is_dir():
        parser.error(f"not a folder: {root}")

    findings = run(root)
    for f in findings:
        print(f"[{f.severity.upper()}] {f.file}:{f.line} {f.message}")
    print(f"\n{len(findings)} finding(s).")
    if args.json:
        report = json.dumps([asdict(f) for f in findings], indent=2)
        Path(args.json).write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
