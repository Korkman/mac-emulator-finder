#!/usr/bin/env python3
"""Checks emulators.csv, updates.csv and SOURCES.md for mistakes in their form. Changes nothing."""
import collections, csv, datetime, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
SYSTEMS = "windows macos linux haiku ios android web bare".split()
errors = []


def read(name):
    with open(ROOT / name, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    for number, row in enumerate(rows[1:], 2):
        if len(row) != len(rows[0]):
            errors.append(f"{name}, record {number} ({row[0] if row else 'empty'}): {len(row)} fields instead of {len(rows[0])}")
    return [dict(zip(rows[0], row)) for row in rows[1:] if len(row) == len(rows[0])]


def date(text, where):
    try:
        if datetime.date.fromisoformat(text) > datetime.date.today() + datetime.timedelta(1):
            errors.append(f"{where}: {text} is in the future")
    except ValueError:
        errors.append(f"{where}: {text!r} is not a date")


emulators, updates = read("emulators.csv"), read("updates.csv")
names = [e["name"] for e in emulators]
errors += [f"emulators.csv: {n} is there {c} times" for n, c in collections.Counter(names).items() if c > 1]
for e in emulators:
    for column in ("added", "last_activity"):
        date(e[column], f"{e['name']}, {column}")
    if not re.fullmatch(r"\d{4}", e["active_since"]):  # the year alone is enough
        date(e["active_since"], f"{e['name']}, active_since")
    for column in ("links", "mac", "kind", "ease_of_use", "maturity", "available_as"):
        if not e[column]:
            errors.append(f"{e['name']}: {column} is empty")
    if not any(e[s] for s in SYSTEMS):
        errors.append(f"{e['name']}: available for no system")

count, seen = collections.Counter(), set()
for u in updates:
    where = f"updates.csv, {u['emulators']} {u['version']}"
    date(u["date"], where)
    if not u["version"] or not u["changes"]:
        errors.append(f"{where}: version or changes are empty")
    for name in u["emulators"].split("; "):
        count[name] += 1
        if name not in names:
            errors.append(f"{where}: no emulator is called {name!r}")
        if (name, u["version"]) in seen:
            errors.append(f"{where}: is there twice")
        seen.add((name, u["version"]))
errors += [f"updates.csv: {n} has {c} releases, ten are enough" for n, c in count.items() if c > 10]
dates = [u["date"] for u in updates]
if dates != sorted(dates, reverse=True):
    errors.append("updates.csv: not sorted by date, newest first")

listed = set()
for line in (ROOT / "SOURCES.md").read_text(encoding="utf-8").split("## The emulators")[1].splitlines():
    if line.startswith("| "):
        cell = line.split("|")[1].strip()
        listed |= {cell, *re.split(r", ", cell)}
errors += [f"SOURCES.md: {n} is missing in the tables" for n in names if n not in listed]

print("\n".join(errors) or f"No errors in {len(emulators)} emulators and {len(updates)} releases.")
sys.exit(bool(errors))
