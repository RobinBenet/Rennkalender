# Wöchentliche Aktualisierung

1. Für die Rennen der nächsten Wochen offizielle Zeitpläne der Veranstalter suchen.
2. In `data/<serie>.json` `start` (Ortszeit in `tz` des Events) und `minutes` eintragen, `estimated` auf `false`.
   `klassiker.json` und `endurance.json` enthalten Kopien und müssen mitgeändert werden.
3. Formel 1: Zeiten aus https://github.com/sportstimes/f1 (`_db/f1/<jahr>.json`, UTC) abgleichen.
4. Verschobene oder abgesagte Termine anpassen. Offen zu prüfen:
   - ELMS Le Castellet (möglicherweise verlegt)
   - Le Mans Cup Portimão (ELMS wurde auf den 16.10. verlegt, der Cup steht noch auf dem 02.10.)
   - Porsche Sprint Challenge: offizieller Kalender; Zandvoort ist aus einem Reiseangebot abgeleitet
   - GT1: bisher keine Serie mit Kalender 2027 gefunden
5. `key`-Werte und Dateinamen nie ändern, sonst entstehen doppelte Termine bzw. brechen Abos.
6. Nur Qualifyings und Rennen (bei Rallyes die Etappen), keine Trainings, keine Ganztagestermine.
7. Bewusst nicht enthalten, nicht aufnehmen: NASCAR, IndyCar (auch Indy 500), Formel E, Super GT,
   Formel 2, Formel 3, Supercars, Superbike-WM, BTCC, 24h Dubai, Porsche Supercup.
8. Saison 2028 in dieselben Dateien eintragen, sobald Termine veröffentlicht sind (build.py und check.py
   erlauben beliebige Jahre; `key` bleibt gleich, die UID enthält das Jahr).
9. Wenn sich Daten geändert haben: `python3 build.py`, `python3 check.py`, committen, pushen.
   Ohne Änderung nichts committen.
10. `url` und `info` an den Events (Sender-Links) erhalten. Formel 1: Aufteilung ORF/ServusTV laut
    https://der.orf.at/unternehmen/aktuell/formel1_fahrplan104.html, für jede neue Saison neu prüfen.
11. 24h-Prolog (02.–04.04.): prüfen, ob es ein Qualifying gibt, und dann ergänzen.
12. Klassiker-Titel: ohne Kalendernamen (`"prefix": false`), mit Ort im Feld `ort`.
13. Beschreibungen kurz halten, Stichworte statt Sätze; in Titeln kein „Zeit geschätzt“ (das setzt build.py in die Beschreibung).
14. Langstreckenrennen (mehrere Stunden) gehören in `endurance.json`, andere Klassiker (Dakar, Monaco) in `klassiker.json`.
