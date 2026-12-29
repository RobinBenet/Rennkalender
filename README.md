# Rennkalender

Abo-Kalender für Apple Kalender: eine Datei pro Serie, Qualifyings und Rennen ohne Trainings (bei Rallyes die Etappen).

**Uhrzeiten:** Termine mit „(Zeit geschätzt)“ haben noch keinen offiziellen Zeitplan. Die Formel-1-Zeiten
stammen aus [sportstimes/f1](https://github.com/sportstimes/f1) (MIT-Lizenz, siehe `LICENSE-sportstimes`).

## Abo-Links

In Apple Kalender: Ablage → Neues Kalenderabonnement (iPhone: Kalender → Kalender → Kalenderabo hinzufügen), dann Basis + Dateiname einfügen.
Basis: `https://raw.githubusercontent.com/RobinBenet/rennkalender/main/calendars/`

| Kalender | Datei |
|---|---|
| WEC | `wec.ics` |
| IMSA | `imsa.ics` |
| DTM | `dtm.ics` |
| Formel 1 | `formel-1.ics` |
| MotoGP | `motogp.ics` |
| European Le Mans Series | `elms.ics` |
| Asian Le Mans Series | `asian-le-mans.ics` |
| Michelin Le Mans Cup | `le-mans-cup.ics` |
| GT World Challenge Europe | `gtwc-europe.ics` |
| Intercontinental GT Challenge | `igtc.ics` |
| Nürburgring Langstrecken-Serie | `nls.ics` |
| 24h Nürburgring | `24h-nuerburgring.ics` |
| GT2 European Series | `gt2-europe.ics` |
| Porsche Carrera Cup Deutschland | `porsche-carrera-cup.ics` |
| Porsche Sprint Challenge Deutschland (Nachfolger des Sports Cup) | `porsche-sprint-challenge.ics` |
| Rallye-WM | `wrc.ics` |
| Rallye Dakar | `dakar.ics` |
| Klassiker & Einzelevents (doppelt sich mit den Serien) | `klassiker.ics` |

Neu bauen: `python3 build.py`, prüfen: `python3 check.py`
