#!/usr/bin/env python3
"""Reads the current aggregate figures of the Slowlock Screen Time Report 2027.

Standard library only. Usage:

    python3 fetch.py            print the figures
    python3 fetch.py --save     also write snapshots/<day>.json
"""
import datetime
import json
import pathlib
import sys
import urllib.request

URL = "https://benderlabs.app/api/studie.php"


def minutes(value):
    """85 -> "1 h 25 min". None means the value is below its publication threshold."""
    if value is None:
        return "not published yet"
    sign = "-" if value < 0 else ""
    hours, rest = divmod(abs(int(value)), 60)
    return f"{sign}{hours} h {rest:02d} min" if hours else f"{sign}{rest} min"


def fetch():
    request = urllib.request.Request(URL, headers={"User-Agent": "slowlock-study-fetch/1.0"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def report(data):
    n = data["n"]
    print(f"Entries:            {n}")
    print(f"Most recent entry:  {data.get('stand') or 'none yet'}")
    if n < data["ab_werte"]:
        print(f"Medians appear from {data['ab_werte']} entries.")
    else:
        print(f"Median guess:       {minutes(data['median_geschaetzt'])}")
        print(f"Median measured:    {minutes(data['median_echt'])}")
        print(f"Median error:       {minutes(data['median_diff'])} (measured minus estimated, per person)")
    for title, key in (("Age group", "gruppen"), ("Biggest time sink", "apps")):
        rows = data.get(key)
        if not rows:
            continue
        print(f"\n{title}")
        for row in rows:
            name = row["gruppe"] or "prefer not to say"
            print(f"  {name:<18} n {row['n']:>5}   error {minutes(row['median_diff'])}")
    if n < data["ab_report"]:
        print(f"Breakdowns appear from {data['ab_report']} entries, with at least 30 per group.")


def main():
    data = fetch()
    report(data)
    if "--save" in sys.argv:
        day = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
        target = pathlib.Path(__file__).parent / "snapshots" / f"{day}.json"
        target.parent.mkdir(exist_ok=True)
        target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"\nSaved {target.relative_to(pathlib.Path(__file__).parent)}")


if __name__ == "__main__":
    main()
