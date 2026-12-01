# import ist das feste Python-Wort für das Laden eines vorhandenen Moduls.
# Das Modul csv gehört zur Standardbibliothek von Python.
# Python bringt dieses Modul schon mit, deshalb wird kein Zusatzpaket installiert.
# Der Import macht den Namen csv und seine Funktionen in diesem Skript verfügbar.
import csv
# import ist das feste Python-Wort für das Laden eines vorhandenen Moduls.
# Das Modul pathlib gehört zur Standardbibliothek von Python.
# Python bringt dieses Modul schon mit, deshalb wird kein Zusatzpaket installiert.
# Der Import macht den Namen Path und seine Funktionen in diesem Skript verfügbar.
from pathlib import Path
# import ist das feste Python-Wort für das Laden eines vorhandenen Moduls.
# Das Modul datetime gehört zur Standardbibliothek von Python.
# Python bringt dieses Modul schon mit, deshalb wird kein Zusatzpaket installiert.
# Der Import macht den Namen datetime und seine Klasse datetime in diesem Skript verfügbar.
from datetime import datetime
# import ist das feste Python-Wort für das Laden eines vorhandenen Moduls.
# Das Modul subprocess gehört zur Standardbibliothek von Python.
# Python bringt dieses Modul schon mit, deshalb wird kein Zusatzpaket installiert.
# Der Import macht Funktionen zum Starten eines einfachen Systembefehls verfügbar.
import subprocess
# import ist das feste Python-Wort für das Laden eines vorhandenen Moduls.
# Das Modul os gehört zur Standardbibliothek von Python.
# Python bringt dieses Modul schon mit, deshalb wird kein Zusatzpaket installiert.
# Der Import macht unter anderem die Prüfung os.name für das Betriebssystem verfügbar.
import os

# Das Wort "print" ist ein fest eingebauter Python-Name.
# Die Funktion print() gibt Text auf dem Bildschirm aus.
print("Mein IT-Support Diagnose-Tool")

# def ist das feste Python-Wort für das Erstellen einer Funktion.
# Der Name "neues_ticket_erstellen" wird für die neue Funktion festgelegt.
# Die runde Klammer () enthält die Angaben, die beim Aufruf an die Funktion übergeben werden.
# In diesem Fall werden keine Angaben übergeben.
# Der Doppelpunkt ":" beendet die Funktionsüberschrift.
# Alle nachfolgenden eingerückten Zeilen gehören zur Funktion.
def neues_ticket_erstellen():
    # print() gibt eine Überschrift aus.
    # Der Text zwischen den Anführungszeichen ist vom Typ Text.
    print("Neues Ticket erstellen:")

    # input() wartet auf Tastatureingabe.
    # Das Zeichen "=" speichert den eingegebenen Text in der Variable name.
    # Die Variable name enthält am Ende einen Wert vom Datentyp Text.
    name = input("Name: ").strip()
    # strip() entfernt Leerzeichen am Anfang und am Ende.
    # Das Ergebnis wird wieder unter dem Namen abteilung gespeichert.
    abteilung = input("Abteilung: ").strip()
    # strip() entfernt Leerzeichen am Anfang und am Ende.
    # Das Ergebnis wird unter dem Namen problem gespeichert.
    problem = input("Problem: ").strip()
    # strip() entfernt Leerzeichen am Anfang und am Ende.
    # Das Ergebnis wird unter dem Namen prioritaet gespeichert.
    prioritaet = input("Priorität: ").strip()
    # strip() entfernt Leerzeichen am Anfang und am Ende.
    # Das Ergebnis wird unter dem Namen status gespeichert.
    status = input("Status: ").strip()

    # if prüft, ob eine Bedingung wahr ist.
    # Die Prüfung mit "==" vergleicht zwei Texte auf Gleichheit.
    # Eine leere Zeichenkette wird mit den Anführungszeichen "" dargestellt.
    # Das Wort or verbindet mehrere einzelne Bedingungen.
    # Die gesamte Bedingung ist wahr, wenn mindestens eine Eingabe leer ist.
    if (name == "" or abteilung == "" or problem == "" or
            prioritaet == "" or status == ""):
        # Diese eingerückte Zeile gehört zum if-Block.
        # print() zeigt eine Fehlermeldung auf dem Bildschirm.
        print("Fehler: Keine Eingabe darf leer sein.")
        # return beendet die Funktion vor dem Schreiben der Datei.
        # Kein weiterer Wert wird zurückgegeben.
        return

    # try beginnt einen geschützten Bereich für mögliche Dateifehler.
    # Die folgenden eingerückten Zeilen werden standardmäßig ausgeführt.
    try:
        # open() ist eine eingebaute Python-Funktion zum Öffnen einer Datei.
        # Der erste Wert ist der relative Dateipfad ab dem Projektordner.
        # Das Zeichen "a" bedeutet append, also neue Inhalte anhängen.
        # encoding="utf-8" erlaubt deutsche Umlaute und andere Sonderzeichen.
        # Das Wort with öffnet die Datei und schließt sie danach wieder automatisch.
        # Das Wort as speichert die geöffnete Datei unter dem Namen datei.
        with open("tickets/neue_tickets.txt", "a", encoding="utf-8") as datei:
            # print() schreibt den Namen in die geöffnete Datei.
            # Das Zeichen = existiert hier nicht.
            # Der Punkt . verbindet die Datei mit ihrer Methode write.
            # write() ist eine Methode des Dateityps und fügt Text ein.
            # Die geschweiften Klammern {} sind Platzhalter in einem f-Text.
            # Das Zeichen f vor dem ersten Anführungszeichen ermöglicht Variablen in geschweiften Klammern.
            # Der Ausdruck \n am Ende bedeutet einen Zeilenumbruch.
            datei.write(f"Name: {name}\n")
            # write() schreibt den Wert der Variable abteilung in die Datei.
            # Das Zeichen \n erzeugt einen Zeilenwechsel.
            datei.write(f"Abteilung: {abteilung}\n")
            # write() schreibt den Wert der Variable problem in die Datei.
            datei.write(f"Problem: {problem}\n")
            # write() schreibt den Wert der Variable prioritaet in die Datei.
            datei.write(f"Priorität: {prioritaet}\n")
            # write() schreibt den Wert der Variable status in die Datei.
            datei.write(f"Status: {status}\n")
            # write() fügt eine Leerzeile zwischen zwei gespeicherte Tickets ein.
            datei.write("\n")
    # except OSError startet den Fehlerbehandlungsblock.
    # Ein OSError bedeutet, dass beim Öffnen oder Schreiben ein Betriebsystemfehler auftrat.
    # Das Wort as speichert die Fehlermeldung in der Variable fehler.
    except OSError as fehler:
        # print() zeigt die feste Meldung und den konkreten Fehlertext an.
        # Der Punkt .trennt den festen Text von der Funktion print().
        print("Fehler beim Speichern des Tickets:", fehler)
    # else gehört zum try-Block und läuft nur dann, wenn kein Fehler auftrat.
    else:
        # print() bestätigt die erfolgreiche Speicherung.
        print("Das Ticket wurde in tickets/neue_tickets.txt gespeichert.")

# def ist das feste Python-Wort für das Erstellen einer Funktion.
# Der Name bestehende_tickets_anzeigen wird für diese neue Funktion festgelegt.
# Die runden Klammern () enthalten keine zu übergebenden Angaben.
# Der Doppelpunkt ":" beendet die Funktionsüberschrift.
# Jede folgende eingerückte Zeile gehört zur Funktion.
def bestehende_tickets_anzeigen():
    # print() zeigt eine Überschrift als Text auf dem Bildschirm.
    print("Bestehende Tickets")
    # try beginnt einen geschützten Bereich für mögliche Dateifehler.
    # Die folgende eingerückte Dateioperation wird normal ausgeführt.
    try:
        # open() ist eine eingebaute Python-Funktion zum Öffnen einer Datei.
        # Der Text "data/tickets.csv" ist der relative Pfad ab dem Projektordner.
        # Das Zeichen "r" bedeutet read, also Lesen.
        # encoding="utf-8" legt die Zeichencodierung für deutsche Umlaute fest.
        # Das Wort with sorgt dafür, dass die Datei danach automatisch geschlossen wird.
        # Das Wort as speichert die geöffnete Datei unter dem Namen datei.
        with open("data/tickets.csv", "r", encoding="utf-8") as datei:
            # csv.DictReader() erstellt einen CSV-Leser aus dem Modul csv.
            # Der Punkt . trennt das Modul csv von seiner Funktion DictReader().
            # Das Modul liest die erste Zeile als Spaltennamen.
            # Jede weitere Zeile wird später als Dictionary mit Schlüssel und Wert verwendet.
            # Das Zeichen "=" speichert den Leser in der Variable leser.
            leser = csv.DictReader(datei)
            # for ist das feste Python-Wort für eine Schleife.
            # ticket wird bei jedem Durchlauf zum Dictionary einer einzelnen CSV-Zeile.
            # Das Schlüsselwort in trennt die Variable ticket vom Datenbestand leser.
            # Der Doppelpunkt ":" beendet die Schleifenüberschrift.
            # Die eingerückten Zeilen laufen einmal für jede Ticket-Zeile.
            for ticket in leser:
                # print() gibt die feste Überschrift "Ticket" aus.
                # Das Komma "," trennt mehrere print()-Angaben.
                # ticket["ticket_id"] sucht den Wert mit dem Schlüssel ticket_id.
                # Die eckigen Klammern [] greifen auf diesen Wert im Dictionary zu.
                print("Ticket:", ticket["ticket_id"])
                # ticket["problem"] sucht den Wert mit dem Schlüssel problem.
                print("Problem:", ticket["problem"])
                # ticket["prioritaet"] sucht den Wert mit dem Schlüssel prioritaet.
                print("Priorität:", ticket["prioritaet"])
                # ticket["status"] sucht den Wert mit dem Schlüssel status.
                print("Status:", ticket["status"])
                print("Abteilung:", ticket["abteilung"])
                # print() gibt eine Trennlinie aus Textzeichen aus.
                print("-" * 40)
    # except FileNotFoundError behandelt den Fehler einer fehlenden Datei.
    # Das Wort as speichert den Fehlerdetails unter dem Namen fehler.
    except FileNotFoundError as fehler:
        # print() zeigt eine verständliche Meldung und den Fehlertext.
        print("Fehler: data/tickets.csv wurde nicht gefunden.", fehler)
    # except OSError behandelt andere mögliche Betriebsystemfehler beim Lesen.
    except OSError as fehler:
        # print() zeigt eine verständliche Meldung und den Fehlertext.
        print("Fehler beim Lesen der Ticketdatei:", fehler)

# def ist das feste Python-Wort für das Erstellen einer Funktion.
# Der Name benutzerliste_anzeigen wird für diese neue Funktion festgelegt.
# Die runden Klammern () enthalten keine zu übergebenden Angaben.
# Der Doppelpunkt ":" beendet die Funktionsüberschrift.
# Alle eingerückten Zeilen darunter gehören zur Funktion.
def benutzerliste_anzeigen():
    # print() gibt eine Überschrift als Text aus.
    print("Benutzerliste")
    # try beginnt einen geschützten Bereich für mögliche Dateifehler.
    # Die folgenden eingerückten Zeilen werden normal ausgeführt.
    try:
        # open() ist eine eingebaute Python-Funktion zum Öffnen einer Datei.
        # "data/benutzer.csv" ist der relative Pfad ab dem Projektordner.
        # Das Zeichen "r" bedeutet read, also Lesen.
        # encoding="utf-8" erlaubt deutsche Umlaute.
        # Das Wort with schließt die Datei nach dem Block automatisch.
        # Das Wort as speichert die geöffnete Datei in der Variable datei.
        with open("data/benutzer.csv", "r", encoding="utf-8") as datei:
            # csv.DictReader() erstellt einen Leser aus dem Modul csv.
            # Der Punkt . verbindet das Modul csv mit der Funktion DictReader().
            # Die erste CSV-Zeile enthält die Spaltennamen.
            # Das Zeichen "=" speichert den Leser in der Variable leser.
            leser = csv.DictReader(datei)
            # for startet eine Schleife über alle gelesenen CSV-Zeilen.
            # benutzer enthält bei jedem Durchlauf ein Dictionary.
            # Der Doppelpunkt ":" beendet die Schleifenüberschrift.
            # Die eingerückten Zeilen werden für jeden Benutzer ausgeführt.
            for benutzer in leser:
                # print() gibt den Benutzernamen mit dem Schlüssel username aus.
                # Die eckigen Klammern [] greifen auf einen Dictionary-Wert zu.
                print("Username:", benutzer["username"])
                # print() gibt den vollständigen Namen aus.
                print("Name:", benutzer["name"])
                # print() gibt die Abteilung aus.
                print("Abteilung:", benutzer["abteilung"])
                # print() gibt die Rolle aus.
                print("Rolle:", benutzer["rolle"])
                # print() gibt den Status aus.
                print("Status:", benutzer["status"])

                # if startet eine Bedingung für den Benutzerstatus.
                # Das Zeichen != bedeutet "ist ungleich".
                # Die Zeichen == würden dagegen "ist gleich" bedeuten.
                # Der Vergleich prüft, ob der Status nicht "aktiv" ist.
                if benutzer["status"] != "aktiv":
                    # Diese eingerückte Zeile gehört zum if-Block.
                    # print() gibt eine Warnmeldung mit dem Benutzernamen aus.
                    print("Warnung: Benutzer ist gesperrt oder inaktiv.")

                # print() gibt eine Trennlinie aus.
                print("-" * 40)
    # except FileNotFoundError startet den Fehlerblock für eine fehlende Datei.
    # Das Wort as speichert das Fehlerobjekt in der Variable fehler.
    except FileNotFoundError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler: data/benutzer.csv wurde nicht gefunden.", fehler)
    # except OSError behandelt andere mögliche Fehler beim Dateizugriff.
    except OSError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler beim Lesen der Benutzerdatei:", fehler)

# def ist das feste Python-Wort für das Erstellen einer Funktion.
# Der Name inventarliste_anzeigen wird für diese neue Funktion festgelegt.
# Die runden Klammern () enthalten keine zu übergebenden Angaben.
# Der Doppelpunkt ":" beendet die Funktionsüberschrift.
# Alle eingerückten Zeilen darunter gehören zur Funktion.
def inventarliste_anzeigen():
    # print() gibt eine Überschrift als Text aus.
    print("Inventarliste")
    # try beginnt einen geschützten Bereich für mögliche Dateifehler.
    # Die folgenden eingerückten Zeilen werden normal ausgeführt.
    try:
        # open() ist eine eingebaute Python-Funktion zum Öffnen einer Datei.
        # "data/inventar.csv" ist der relative Pfad ab dem Projektordner.
        # Das Zeichen "r" bedeutet read, also Lesen.
        # encoding="utf-8" erlaubt deutsche Umlaute.
        # Das Wort with schließt die Datei nach dem Block automatisch.
        # Das Wort as speichert die geöffnete Datei in der Variable datei.
        with open("data/inventar.csv", "r", encoding="utf-8") as datei:
            # csv.DictReader() erstellt einen Leser aus dem Modul csv.
            # Der Punkt . verbindet das Modul csv mit der Funktion DictReader().
            # Die erste CSV-Zeile enthält die Spaltennamen.
            # Das Zeichen "=" speichert den Leser in der Variable leser.
            leser = csv.DictReader(datei)
            # for startet eine Schleife über alle gelesenen CSV-Zeilen.
            # geraet enthält bei jedem Durchlauf ein Dictionary.
            # Der Doppelpunkt ":" beendet die Schleifenüberschrift.
            # Die eingerückten Zeilen werden für jedes Gerät ausgeführt.
            for geraet in leser:
                # print() gibt die Geräte-ID aus.
                # Die eckigen Klammern [] greifen auf einen Dictionary-Wert zu.
                print("Geräte-ID:", geraet["geraete_id"])
                # print() gibt den Gerätenamen aus.
                print("Gerät:", geraet["geraet"])
                # print() gibt den Benutzer des Geräts aus.
                print("Benutzer:", geraet["benutzer"])
                # print() gibt die Abteilung aus.
                print("Abteilung:", geraet["abteilung"])
                # print() gibt den Standort aus.
                print("Standort:", geraet["standort"])
                # print() gibt den Geräte-Status aus.
                print("Status:", geraet["status"])

                # if startet eine Bedingung für besondere Geräte-Status.
                # Das Zeichen != bedeutet "ist ungleich".
                # Das Zeichen == würde "ist gleich" bedeuten.
                # Der Wert status wird einmal in eine neue Variable gespeichert.
                status = geraet["status"].strip().lower()
                # Die Bedingung prüft drei mögliche Warnzustände.
                # Das Wort or verbindet diese drei Vergleiche.
                if status == "defekt" or status == "wartung" or status == "verloren":
                    # Diese eingerückte Zeile gehört zum if-Block.
                    # print() gibt eine Warnmeldung und die Geräte-ID aus.
                    print("Warnung: Gerät ist defekt, in Wartung oder verloren.")

                # print() gibt eine Trennlinie aus.
                print("-" * 40)
    # except FileNotFoundError startet den Fehlerblock für eine fehlende Datei.
    # Das Wort as speichert das Fehlerobjekt in der Variable fehler.
    except FileNotFoundError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler: data/inventar.csv wurde nicht gefunden.", fehler)
    # except OSError behandelt andere mögliche Fehler beim Dateizugriff.
    except OSError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler beim Lesen der Inventardatei:", fehler)

# def ist das feste Python-Wort für das Erstellen einer Funktion.
# Der Name logdatei_durchsuchen wird für diese neue Funktion festgelegt.
# Die runden Klammern () enthalten keine zu übergebenden Angaben.
# Der Doppelpunkt ":" beendet die Funktionsüberschrift.
# Alle eingerückten Zeilen darunter gehören zur Funktion.
def logdatei_durchsuchen():
    # print() gibt eine Überschrift als Text aus.
    print("Logdatei durchsuchen")
    # input() wartet auf eine Eingabe des Benutzers.
    # Das Zeichen "=" speichert den eingegebenen Text in der Variable suchwort.
    # strip() entfernt Leerzeichen am Anfang und am Ende.
    suchwort = input("Suchwort eingeben: ").strip()

    # if prüft mit ==, ob das Suchwort eine leere Zeichenkette ist.
    # Das Zeichen "" stellt eine leere Zeichenkette dar.
    if suchwort == "":
        # Diese eingerückte Zeile gehört zum if-Block.
        # print() zeigt eine verständliche Fehlermeldung.
        print("Fehler: Bitte ein Suchwort eingeben.")
        # return beendet die Funktion vor dem Dateizugriff.
        return

    # Eine Variable vom Typ ganze Zahl speichert die Anzahl gefundener Treffer.
    # Das Gleichheitszeichen = setzt den Anfangswert 0.
    trefferanzahl = 0
    # lower() wandelt den Suchtext in Kleinbuchstaben um.
    # Der Punkt . verbindet die Variable suchwort mit ihrer Methode lower().
    # Das Ergebnis wird wieder in suchwort gespeichert.
    suchwort = suchwort.lower()
    print("Suche nach:", suchwort)

    # try beginnt einen geschützten Bereich für mögliche Dateifehler.
    # Die folgenden eingerückten Zeilen werden normal ausgeführt.
    try:
        # open() ist eine eingebaute Python-Funktion zum Öffnen einer Datei.
        # "logs/server.log" ist der relative Pfad ab dem Projektordner.
        # Das Zeichen "r" bedeutet read, also Lesen.
        # encoding="utf-8" legt die Textcodierung fest.
        # Das Wort with schließt die Datei nach dem Block automatisch.
        # Das Wort as speichert die geöffnete Datei in der Variable datei.
        with open("logs/server.log", "r", encoding="utf-8") as datei:
            # for startet eine Schleife über jede einzelne Zeile der Datei.
            # zeile speichert bei jedem Durchlauf den Text einer Zeile.
            # Der Doppelpunkt ":" beendet die Schleifenüberschrift.
            # Die eingerückten Zeilen laufen für jede vorhandene Logzeile.
            for zeile in datei:
                # lower() wandelt die aktuelle Logzeile in Kleinbuchstaben um.
                # Das Ergebnis wird direkt mit dem in Kleinbuchstaben gespeicherten Suchwort verglichen.
                # Das Wort in prüft, ob suchwort innerhalb der umgewandelten Zeile vorkommt.
                if suchwort in zeile.lower():
                    # strip() entfernt Leerzeichen und Zeilenumbrüche am Zeilenrand.
                    # print() gibt nur die bereinigte passende Logzeile aus.
                    print(zeile.strip())
                    # Das Zeichen += bedeutet eine Addition und direkte Speicherung.
                    # Hier wird der Wert der Variable trefferanzahl um 1 erhöht.
                    trefferanzahl += 1

            # if prüft, ob beim Durchlaufen keine Treffer gefunden wurden.
            # Das Zeichen == vergleicht den Wert mit der ganzen Zahl 0.
            if trefferanzahl == 0:
                # Diese eingerückte Zeile gehört zum if-Block.
                # print() zeigt eine Meldung, wenn kein Treffer gefunden wurde.
                print("Keine passende Zeile gefunden.")
            # else gehört zu demselben if-Block.
            else:
                # print() gibt die Anzahl gefundener Textzeilen aus.
                print("Gefundene Treffer:", trefferanzahl)
    # except FileNotFoundError startet den Fehlerblock für eine fehlende Datei.
    # Das Wort as speichert das Fehlerobjekt in der Variable fehler.
    except FileNotFoundError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler: logs/server.log wurde nicht gefunden.", fehler)
    # except OSError behandelt andere mögliche Fehler beim Dateizugriff.
    except OSError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler beim Lesen der Logdatei:", fehler)

# def ist das feste Python-Wort für das Erstellen einer Funktion.
# Der Name ordner_analysieren wird für diese neue Funktion festgelegt.
# Die runden Klammern () enthalten keine zu übergebenden Angaben.
# Der Doppelpunkt ":" beendet die Funktionsüberschrift.
# Alle eingerückten Zeilen darunter gehören zur Funktion.
def ordner_analysieren():
    # print() gibt eine Überschrift als Text aus.
    print("Ordner analysieren")
    # input() wartet auf die Eingabe eines Ordnerpfads.
    # strip() entfernt Leerzeichen am Anfang und am Ende.
    # Das Zeichen "=" speichert den bereinigten Text in der Variable eingabe.
    eingabe = input("Ordnerpfad eingeben: ").strip()

    # if prüft mit ==, ob eingabe eine leere Zeichenkette ist.
    # Die Zeichen "" stellen einen Text ohne Inhalt dar.
    if eingabe == "":
        # Diese eingerückte Zeile gehört zum if-Block.
        # print() zeigt eine verständliche Fehlermeldung.
        print("Fehler: Bitte einen Ordnerpfad eingeben.")
        # return beendet die Funktion vor dem Zugriff auf das Dateisystem.
        return

    # Path() erstellt aus dem eingegebenen Text ein Path-Objekt.
    # Der Punkt . verbindet den Namen Path mit der Klasse aus dem Modul pathlib.
    # Das Gleichheitszeichen = speichert das Objekt in der Variable pfad.
    pfad = Path(eingabe)

    # try beginnt einen geschützten Bereich für mögliche Dateisystemfehler.
    # Die folgenden eingerückten Zeilen werden normal ausgeführt.
    try:
        # exists() prüft, ob der angegebene Pfad überhaupt existiert.
        # Der Punkt . verbindet das Path-Objekt pfad mit seiner Methode exists().
        # is_dir() prüft, ob dieser Pfad ein vorhandener Ordner ist.
        # Das Wort and verbindet beide Wahrheitswerte.
        if pfad.exists() and pfad.is_dir():
            # Ein Wert vom Typ ganze Zahl speichert die Anzahl gefundener Dateien.
            # Das Zeichen = setzt den Anfangswert auf 0.
            dateien = 0
            # Ein Wert vom Typ ganze Zahl speichert die Anzahl gefundener Unterordner.
            ordner = 0
            # for startet eine Schleife über alle direkten Einträge des Ordners.
            # eintrag enthält bei jedem Durchlauf ein neues Path-Objekt.
            # iterdir() liefert alle direkten Einträge des Pfads.
            # Der Doppelpunkt ":" beendet die Schleifenüberschrift.
            # Die eingerückten Zeilen laufen für jeden Eintrag.
            for eintrag in pfad.iterdir():
                # is_file() prüft, ob eintrag eine Datei ist.
                # Der Punkt . verbindet eintrag mit seiner Methode is_file().
                if eintrag.is_file():
                    # += erhöht den Wert dateien um eine ganze Zahl.
                    # Die Bedeutung entspricht dateien = dateien + 1.
                    dateien += 1
                # elif prüft die nächste Bedingung nur, wenn is_file() falsch war.
                # is_dir() prüft, ob eintrag ein Unterordner ist.
                elif eintrag.is_dir():
                    # += erhöht den Wert ordner um eine ganze Zahl.
                    ordner += 1

            # print() gibt die feste Beschriftung und den gezählten Wert aus.
            # Das Komma "," trennt beide Werte für die Ausgabe.
            print("Analyse des Ordners:", pfad)
            print("Dateien:", dateien)
            # print() gibt die Anzahl der direkten Unterordner aus.
            print("Unterordner:", ordner)
        # else gehört zum if-Block und läuft, wenn der Pfad fehlt oder kein Ordner ist.
        else:
            # print() gibt eine verständliche Meldung aus.
            print("Der Ordner wurde nicht gefunden.")
    # except PermissionError behandelt den besonderen Fehler fehlender Leseberechtigung.
    # Das Wort as speichert das Fehlerobjekt in der Variable fehler.
    except PermissionError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler: Der Ordner darf nicht gelesen werden.", fehler)
    # except OSError behandelt andere mögliche Betriebsystemfehler.
    except OSError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler beim Analysieren des Ordners:", fehler)

# def ist das feste Python-Wort für das Erstellen einer Funktion.
# Der Name systemreport_erstellen wird für diese neue Funktion festgelegt.
# Die runden Klammern () enthalten keine zu übergebenden Angaben.
# Der Doppelpunkt ":" beendet die Funktionsüberschrift.
# Alle eingerückten Zeilen darunter gehören zur Funktion.
def systemreport_erstellen():
    # print() gibt eine Überschrift als Text aus.
    print("Systemreport erstellen")

    # try beginnt einen geschützten Bereich für mögliche Fehler.
    # Die folgenden eingerückten Zeilen werden normal ausgeführt.
    try:
        # datetime.now() liest Datum und Uhrzeit des aktuellen Systems.
        # Der Punkt . verbindet die Klasse datetime mit ihrer Methode now().
        # Das Zeichen "=" speichert den Zeitpunkt in der Variable zeitpunkt.
        zeitpunkt = datetime.now()
        # strftime() wandelt den Zeitpunkt in einen formatierten Text um.
        # Der Doppelpunkt steht nicht hier, sondern in der Aufrufzeichenkette.
        # Das Zeichen % beginnt eine Datums- oder Uhrzeitangabe im Muster.
        datum_uhrzeit = zeitpunkt.strftime("%d.%m.%Y %H:%M:%S")

        # Path.cwd() liefert den aktuellen Arbeitsordner als Path-Objekt.
        # Der Punkt . verbindet die Klasse Path mit ihrer Methode cwd().
        # Das Zeichen "=" speichert den Ordner in der Variable projektordner.
        projektordner = Path.cwd()
        # rglob("*") sucht alle Dateien und Unterordner rekursiv.
        # Der Stern * bedeutet in diesem Aufruf alle Namen.
        # Die Schleife is_file() prüft jeden gefundenen Eintrag auf eine Datei.
        # sum() addiert die Wahrheitswerte True als 1 und False als 0.
        # Ein Eintrag aus ".git" wird durch die Bedingung nicht mitgezählt.
        dateianzahl = sum(
            1 for eintrag in projektordner.rglob("*")
            if eintrag.is_file() and ".git" not in eintrag.parts
        )

        # os.name enthält den Namen der Betriebssystemfamilie als Text.
        # Das Zeichen == prüft, ob Python unter Windows läuft.
        if os.name == "nt":
            # Eine Liste enthält mehrere Textwerte für den Windows-Systembefehl.
            # cmd ist das Windows-Befehlsprogramm.
            # /c bedeutet, dass der folgende Befehl ausgeführt und cmd danach beendet wird.
            befehl = ["cmd", "/c", "ver"]
        # else läuft, wenn os.name nicht "nt", also zum Beispiel Linux ist.
        else:
            # Eine Liste enthält den Linux- oder WSL-Befehl uname.
            # -r fordert die Kernel-Versionsnummer an.
            befehl = ["uname", "-r"]

        # subprocess.run() startet den in befehl gespeicherten Systembefehl.
        # capture_output=True speichert Ausgabe und Fehler getrennt statt direkt anzuzeigen.
        # text=True wandelt die Ausgabe in einen Python-Text um.
        # Das Zeichen "=" speichert das Ergebnis in der Variable ergebnis.
        ergebnis = subprocess.run(
            befehl,
            capture_output=True,
            text=True
        )
        # stdout enthält die normale Ausgabe des Befehls als Text.
        # strip() entfernt Leerzeichen und Zeilenumbrüche am Rand.
        systemausgabe = ergebnis.stdout.strip()

        # warnungen speichert die Anzahl gefundener Warnzeilen als ganze Zahl.
        warnungen = 0
        # fehlerliste speichert die Anzahl gefundener Fehlerzeilen als ganze Zahl.
        fehlerliste = 0
        # open() öffnet die Logdatei zum Lesen.
        # Das Zeichen "r" bedeutet read.
        # encoding="utf-8" legt die deutsche Zeichencodierung fest.
        # Das Wort as speichert die geöffnete Datei in der Variable datei.
        with open("logs/server.log", "r", encoding="utf-8") as datei:
            # for startet eine Schleife über jede Logzeile.
            # zeile enthält bei jedem Durchlauf eine einzelne Textzeile.
            for zeile in datei:
                # upper() wandelt die Zeile in Großbuchstaben um.
                # Der Punkt . verbindet zeile mit ihrer Methode upper().
                großgeschrieben = zeile.upper()
                # Das Wort in prüft, ob WARN in der Großbuchstabenzeile vorkommt.
                if "WARN" in großgeschrieben:
                    # += erhöht warnungen um eine ganze Zahl.
                    warnungen += 1
                # Das Wort in prüft, ob ERROR oder FAILED vorkommt.
                # Das Wort or verbindet beide Bedingungen.
                if "ERROR" in großgeschrieben or "FAILED" in großgeschrieben:
                    # += erhöht fehlerliste um eine ganze Zahl.
                    fehlerliste += 1

        # open() öffnet die Reportdatei zum Schreiben.
        # Das Zeichen "w" bedeutet write und überschreibt eine vorhandene Datei.
        # encoding="utf-8" erlaubt deutsche Sonderzeichen.
        # Das Wort with schließt die Datei automatisch.
        with open("reports/system_report.txt", "w", encoding="utf-8") as datei:
            # write() schreibt Datum und Uhrzeit in die Datei.
            # Das Zeichen \n erzeugt einen Zeilenumbruch.
            datei.write(f"Datum und Uhrzeit: {datum_uhrzeit}\n")
            # write() schreibt den absoluten aktuellen Arbeitsordner.
            datei.write(f"Aktuelles Arbeitsverzeichnis: {projektordner}\n")
            # write() schreibt die gezählte Projektdateianzahl.
            datei.write(f"Anzahl Dateien im Projektordner: {dateianzahl}\n")
            # write() schreibt die Ausgabe des einfachen Systembefehls.
            datei.write(f"Ergebnis Systembefehl: {systemausgabe}\n")
            # write() schreibt die zusammengezählten Warnungszeilen.
            datei.write(f"Warnungen in der Logdatei: {warnungen}\n")
            # write() schreibt die zusammengezählten Fehlerzeilen.
            datei.write(f"Fehler in der Logdatei: {fehlerliste}\n")
            datei.write("Bericht erstellt mit IT-Support Diagnose-Tool\n")

        # print() gibt eine Erfolgsmeldung aus.
        print("Der Report wurde in reports/system_report.txt gespeichert.")
    # except FileNotFoundError behandelt eine fehlende Log- oder Reportdatei.
    # Das Wort as speichert das Fehlerobjekt in der Variable fehler.
    except FileNotFoundError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler: Eine benötigte Datei wurde nicht gefunden.", fehler)
    # except OSError behandelt andere mögliche Dateifehler.
    except OSError as fehler:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler beim Erstellen des Systemreports:", fehler)

# Die Zeichen "==" bilden den Vergleich auf Gleichheit.
# Ein einzelnes "=" würde einen neuen Wert in einer Variable speichern.
# Diese Schleife soll so lange laufen, bis das Programm mit "8" beendet wird.
while True:
    # print() zeigt den ersten Teil der Menüüberschrift an.
    # Der Text zwischen den Anführungszeichen ist vom Typ Text.
    print()
    # print() zeigt eine Leerzeile, damit das Menü übersichtlich aussieht.
    print("IT-Support und Systemadmin Diagnose-Tool")
    # print() zeigt eine kurze Trennlinie aus Textzeichen.
    print("=" * 42)
    # print() gibt einen Menüpunkt aus.
    print("1 Neues Ticket erstellen")
    # print() gibt einen Menüpunkt aus.
    print("2 Bestehende Tickets anzeigen")
    # print() gibt einen Menüpunkt aus.
    print("3 Benutzerliste anzeigen")
    # print() gibt einen Menüpunkt aus.
    print("4 Inventarliste anzeigen")
    # print() gibt einen Menüpunkt aus.
    print("5 Logdatei durchsuchen")
    # print() gibt einen Menüpunkt aus.
    print("6 Ordner analysieren")
    # print() gibt einen Menüpunkt aus.
    print("7 Systemreport erstellen")
    # print() gibt einen Menüpunkt aus.
    print("8 Programm beenden")

    # input() fragt die Tastatureingabe ab.
    # Das Zeichen "=" speichert den eingegebenen Text in der Variable auswahl.
    # Der eingegebene Text ist vom Datentyp Text.
    auswahl = input("Auswahl eingeben: ")

    # strip() entfernt Leerzeichen am Anfang und am Ende des eingegebenen Textes.
    # Das Ergebnis wird wieder in derselben Variable auswahl gespeichert.
    auswahl = auswahl.strip()

    # if startet eine bedingte Prüfung.
    # Der Vergleich prüft, ob auswahl genau den Text "1" enthält.
    # Bei wahr wird der eingerückte print()-Befehl ausgeführt.
    if auswahl == "1":
        # Der Funktionsname ruft die vorher definierte Funktion auf.
        # Die runden Klammern () schließen den Aufruf ab und übergeben keine Werte.
        neues_ticket_erstellen()
    # elif bedeutet "sonst prüfe, ob ...".
    # Bei der Auswahl "2" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "2":
        # bestehende_tickets_anzeigen() ruft die vorher definierte Funktion auf.
        # Die runden Klammern () schließen den Aufruf ab und übergeben keine Angaben.
        bestehende_tickets_anzeigen()
    # Bei der Auswahl "3" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "3":
        # benutzerliste_anzeigen() ruft die vorher definierte Funktion auf.
        # Die runden Klammern () schließen den Aufruf ab und übergeben keine Angaben.
        benutzerliste_anzeigen()
    # Bei der Auswahl "4" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "4":
        # inventarliste_anzeigen() ruft die vorher definierte Funktion auf.
        # Die runden Klammern () schließen den Aufruf ab und übergeben keine Angaben.
        inventarliste_anzeigen()
    # Bei der Auswahl "5" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "5":
        # logdatei_durchsuchen() ruft die vorher definierte Funktion auf.
        # Die runden Klammern () schließen den Aufruf ab und übergeben keine Angaben.
        logdatei_durchsuchen()
    # Bei der Auswahl "6" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "6":
        # ordner_analysieren() ruft die vorher definierte Funktion auf.
        # Die runden Klammern () schließen den Aufruf ab und übergeben keine Angaben.
        ordner_analysieren()
    # Bei der Auswahl "7" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "7":
        # systemreport_erstellen() ruft die vorher definierte Funktion auf.
        # Die runden Klammern () schließen den Aufruf ab und übergeben keine Angaben.
        systemreport_erstellen()
    # Bei der Auswahl "8" wird die Schleife mit break verlassen.
    elif auswahl == "8":
        print("Das Programm wird beendet.")
        # break ist ein fest eingebauter Python-Name.
        # break beendet die nächste umgebende Schleife.
        break
    # else läuft nur dann, wenn keine der vorherigen Bedingungen wahr war.
    else:
        # print() gibt eine verständliche Fehlermeldung aus.
        print("Fehler: Bitte eine Zahl von 1 bis 8 eingeben.")
