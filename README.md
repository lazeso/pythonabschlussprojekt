# Python Abschlussprojekt Tag 4

## Projektname

IT-Support und Systemadmin Diagnose-Tool

## Projektübersicht

Dieses Konsolenprogramm unterstützt grundlegende IT-Support-Aufgaben. Das Programm zeigt ein Menü an und führt die gewählte Funktion aus.

## Voraussetzungen

- Python 3
- Das Terminal muss in diesem Projektordner geöffnet sein:

```text
pythonabschlussprojekt
```

## Programm starten

```bash
python main.py
```

Im Terminal erscheint ein Menü mit den Zahlen 1 bis 8. Eine Eingabe außerhalb dieses Bereichs zeigt eine Fehlermeldung.

## Funktionen

1. Neues Ticket erstellen
2. Bestehende Tickets aus `data/tickets.csv` anzeigen
3. Benutzer aus `data/benutzer.csv` anzeigen
4. Geräte aus `data/inventar.csv` anzeigen
5. Text in `logs/server.log` suchen
6. Dateien und Unterordner eines Ordners zählen
7. Einen Systemreport erstellen
8. Das Programm beenden

## Dateien

- Neue Tickets werden in `tickets/neue_tickets.txt` angehängt.
- Bestehende Tickets werden aus `data/tickets.csv` gelesen.
- Benutzer werden aus `data/benutzer.csv` gelesen.
- Geräte werden aus `data/inventar.csv` gelesen.
- Logeinträge werden aus `logs/server.log` gelesen.
- Der Report wird in `reports/system_report.txt` gespeichert.

Eine vorhandene `reports/system_report.txt` wird beim Erstellen eines neuen Reports überschrieben.
