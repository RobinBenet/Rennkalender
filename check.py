import json, re, sys, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo
root = Path(__file__).resolve().parent; bad = []
data = {p.stem: json.loads(p.read_text()) for p in (root/"data").glob("*.json")}
for p in sorted((root/"calendars").glob("*.ics")):
    raw = p.read_bytes()
    if raw.count(b"\n") != raw.count(b"\r\n"): bad.append((p.name, "kein CRLF"))
    if any(len(l) > 75 for l in raw.split(b"\r\n")): bad.append((p.name, "Zeile zu lang"))
    txt = raw.decode().replace("\r\n ", "")
    if "VALUE=DATE:" in txt: bad.append((p.name, "Ganztagestermin"))
    ev = txt.split("BEGIN:VEVENT")[1:]
    uids = [re.search(r"UID:(\S+)", e)[1] for e in ev]
    if len(uids) != len(set(uids)): bad.append((p.name, "doppelte UID"))
    for e in ev:
        a, b = (dt.datetime.strptime(re.search(k + r":(\d{8}T\d{6}Z)", e)[1], "%Y%m%dT%H%M%SZ") for k in ("DTSTART", "DTEND"))
        if not (b > a and a.year >= 2027): bad.append((p.name, "Zeitfehler"))
# Plausibilität: letzter Renntag je Event liegt am Wochenende (Ausnahmen ausgeben)
for slug, d in data.items():
    for e in d["events"]:
        for s in e["sessions"]:
            day = dt.datetime.fromisoformat(s["start"])
            if s["label"].startswith("Rennen") and s["estimated"] and day.weekday() < 5:
                print("Rennen unter der Woche:", slug, e["name"], day.date(), day.strftime("%a"))
            if s["label"].startswith("Qualifying"):
                races = [x["start"] for x in e["sessions"] if x["label"].startswith(("Rennen", "Sprint"))]
                if races and s["start"] > max(races): bad.append((slug, e["name"], "Quali nach Rennen"))
print("Fehler:", bad or "keine")
sys.exit(1 if bad else 0)
