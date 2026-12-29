#!/usr/bin/env python3
"""Erzeugt calendars/<serie>.ics aus data/<serie>.json. Aufruf: python3 build.py"""
import json, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
UTC = dt.timezone.utc


def esc(s):
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def fold(line):
    """Zeilen auf 75 Bytes umbrechen (RFC 5545), ohne Zeichen zu zerschneiden."""
    out, cur = [], ""
    for ch in line:
        if len((cur + ch).encode()) > 73:
            out.append(cur)
            cur = " "
        cur += ch
    return "\r\n".join(out + [cur])


def stamp(t):
    return t.astimezone(UTC).strftime("%Y%m%dT%H%M%SZ")


def build(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//rennkalender//DE", "CALSCALE:GREGORIAN",
             "METHOD:PUBLISH", f"X-WR-CALNAME:{esc(data['name'])}", "X-WR-TIMEZONE:Europe/Berlin",
             "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    now = stamp(dt.datetime.now(UTC))
    count = 0
    for ev in data["events"]:
        for s in ev["sessions"]:
            year = s["start"][:4]
            name = ev["name"] + (f" ({ev['ort']})" if ev.get("ort") else "")
            title = " · ".join(([data["name"]] if data.get("prefix", True) else []) + [name, s["label"]])
            start = dt.datetime.fromisoformat(s["start"]).replace(tzinfo=ZoneInfo(ev["tz"]))
            end = start.astimezone(UTC) + dt.timedelta(minutes=s["minutes"])
            when = [f"DTSTART:{stamp(start)}", f"DTEND:{stamp(end)}"]
            if s["estimated"]:
                title += " (Zeit geschätzt)"
                note = "Die Uhrzeit ist eine Schätzung, noch kein offizieller Zeitplan."
            else:
                note = "Uhrzeit laut Quelldaten."
            url = s.get("url") or ev.get("url")
            info = s.get("info") or ev.get("info")
            if info:
                note = info + "\n" + note
            lines += ["BEGIN:VEVENT", f"UID:{path.stem}-{year}-{ev['key']}-{s['key']}@rennkalender",
                      f"DTSTAMP:{now}", *when, f"SUMMARY:{esc(title)}", f"LOCATION:{esc(ev['location'])}",
                      f"DESCRIPTION:{esc(note)}", *([f"URL;VALUE=URI:{url}"] if url else []), "TRANSP:TRANSPARENT", "END:VEVENT"]
            count += 1
    lines.append("END:VCALENDAR")
    out = ROOT / "calendars" / f"{path.stem}.ics"
    out.write_bytes(("\r\n".join(fold(x) for x in lines) + "\r\n").encode("utf-8"))
    return count


if __name__ == "__main__":
    (ROOT / "calendars").mkdir(exist_ok=True)
    for p in sorted((ROOT / "data").glob("*.json")):
        print(f"{p.stem:20s} {build(p):4d} Termine")
