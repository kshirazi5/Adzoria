"""Deterministic CSV anonymization for lower-environment refreshes."""

from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path
from typing import Iterable

FIRST_NAMES = ("Avery", "Jordan", "Taylor", "Morgan", "Riley", "Casey", "Quinn", "Skyler")
LAST_NAMES = ("Stone", "Rivera", "Patel", "Nguyen", "Carter", "Brooks", "Reed", "Hayes")
CITIES = ("Springfield", "Riverton", "Fairview", "Madison", "Georgetown", "Franklin")
STATES = ("NY", "CA", "TX", "PA", "IL", "WA")

PII_COLUMNS = {
    "first_name",
    "last_name",
    "email",
    "phone",
    "address",
    "address_line_1",
    "street",
    "city",
    "state",
    "postal_code",
    "zip",
}


def stable_index(value: str, salt: str, size: int) -> int:
    """Return a deterministic list index for a value and salt."""

    digest = hashlib.sha256(f"{salt}:{value}".encode("utf-8")).hexdigest()
    return int(digest[:12], 16) % size


def token(value: str, salt: str, length: int = 10) -> str:
    """Return a short deterministic token that cannot reveal the original value."""

    return hashlib.sha256(f"{salt}:{value}".encode("utf-8")).hexdigest()[:length]


def mask_value(column: str, value: str, salt: str) -> str:
    """Mask a supported PII value while preserving useful debugging shape."""

    if value == "":
        return value

    normalized = column.lower()
    fingerprint = token(value, salt)

    if normalized == "first_name":
        return FIRST_NAMES[stable_index(value, salt, len(FIRST_NAMES))]
    if normalized == "last_name":
        return LAST_NAMES[stable_index(value, salt, len(LAST_NAMES))]
    if normalized == "email":
        return f"user-{fingerprint}@example.invalid"
    if normalized == "phone":
        return f"555-01{stable_index(value, salt, 100):02d}"
    if normalized in {"address", "address_line_1", "street"}:
        return f"{100 + stable_index(value, salt, 900)} Test Data Ave"
    if normalized == "city":
        return CITIES[stable_index(value, salt, len(CITIES))]
    if normalized == "state":
        return STATES[stable_index(value, salt, len(STATES))]
    if normalized in {"postal_code", "zip"}:
        return f"{stable_index(value, salt, 90000) + 10000}"

    return value


def anonymize_rows(rows: Iterable[dict[str, str]], salt: str) -> list[dict[str, str]]:
    """Mask PII columns in an iterable of CSV rows."""

    masked_rows: list[dict[str, str]] = []
    for row in rows:
        masked_rows.append(
            {
                column: mask_value(column, value, salt) if column.lower() in PII_COLUMNS else value
                for column, value in row.items()
            }
        )
    return masked_rows


def anonymize_csv(source: Path, destination: Path, salt: str) -> int:
    """Anonymize a CSV file and return the number of rows written."""

    with source.open(newline="", encoding="utf-8") as input_file:
        reader = csv.DictReader(input_file)
        if reader.fieldnames is None:
            raise ValueError("source CSV must include a header row")
        rows = anonymize_rows(reader, salt)

    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=reader.fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    return len(rows)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Anonymize CSV PII for lower environments.")
    parser.add_argument("source", type=Path, help="Source CSV export")
    parser.add_argument("destination", type=Path, help="Destination masked CSV")
    parser.add_argument("--salt", required=True, help="Secret salt or salt identifier for deterministic masking")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    count = anonymize_csv(args.source, args.destination, args.salt)
    print(f"wrote {count} anonymized rows to {args.destination}")


if __name__ == "__main__":
    main()
