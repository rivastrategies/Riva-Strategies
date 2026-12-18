#!/usr/bin/env python3
"""Remove ungated trackers and verify the shared consent loader."""

import argparse
import re
from pathlib import Path

from gtm import strip_trackers


ROOT = Path(__file__).resolve().parents[1]


def html_files():
    return sorted(path for path in ROOT.rglob("*.html") if ".git" not in path.parts)


UNGATED = re.compile(
    r"googletagmanager\.com/(?:gtm|ns)|googletagmanager\.com/gtag|tracker\.metricool\.com/resources",
    re.IGNORECASE,
)


def validate(document: str):
    errors = []
    if UNGATED.search(document):
        errors.append("ungated GTM, GA4, or Metricool reference")
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()

    changed = 0
    failures = []
    paths = html_files()

    for path in paths:
        document = path.read_text(encoding="utf-8")
        if args.check:
            errors = validate(document)
            if errors:
                failures.append(f"{path.relative_to(ROOT)}: {', '.join(errors)}")
            continue

        updated = strip_trackers(document)
        if updated != document:
            path.write_text(updated, encoding="utf-8")
            changed += 1

    if failures:
        raise SystemExit("\n".join(failures))

    action = "Verified" if args.check else "Updated"
    count = len(paths) if args.check else changed
    print(f"{action} {count} of {len(paths)} HTML files for the consent loader.")


if __name__ == "__main__":
    main()
