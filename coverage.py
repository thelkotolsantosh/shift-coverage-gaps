"""Find unstaffed intervals in a single day's service window."""
import argparse
import csv
import json
import re
from pathlib import Path


def minute(value):
    if value == "24:00":
        return 1440
    if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", value or ""):
        raise ValueError("expected HH:MM in the range 00:00 to 24:00")
    hour, minutes = map(int, value.split(":"))
    return hour * 60 + minutes


def clock(value):
    return f"{value // 60:02}:{value % 60:02}"


def report(lines, opening, closing):
    start, end = minute(opening), minute(closing)
    if end <= start:
        raise ValueError("service window must end after it starts")
    reader = csv.DictReader(lines, strict=True)
    if reader.fieldnames != ["start", "end"]:
        raise ValueError("expected CSV header start,end")
    shifts = []
    for row in reader:
        try:
            if None in row:
                raise ValueError("extra column")
            left, right = minute(row["start"]), minute(row["end"])
            if right <= left:
                raise ValueError("shift must end after it starts")
        except ValueError as exc:
            raise ValueError(f"line {reader.line_num}: {exc}") from exc
        left, right = max(start, left), min(end, right)
        if left < right:
            shifts.append((left, right))
    gaps = []
    cursor = start
    for left, right in sorted(shifts):
        if left > cursor:
            gaps.append((cursor, left))
        cursor = max(cursor, right)
    if cursor < end:
        gaps.append((cursor, end))
    return {"unstaffed_minutes": sum(b-a for a,b in gaps),
            "gaps": [{"start": clock(a), "end": clock(b)} for a,b in gaps]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schedule", type=Path)
    parser.add_argument("--window", nargs=2, required=True, metavar=("OPEN", "CLOSE"))
    args = parser.parse_args()
    try:
        with args.schedule.open(encoding="utf-8-sig", newline="") as source:
            print(json.dumps(report(source, *args.window), indent=2))
    except (ValueError, csv.Error, OSError) as exc:
        parser.exit(2, f"{exc}\n")
