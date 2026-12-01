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
    print("Neues Ticket erstellen")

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
        print("Die Anzeige bestehender Tickets wird noch eingebaut.")
    # Bei der Auswahl "3" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "3":
        print("Die Benutzerliste wird noch eingebaut.")
    # Bei der Auswahl "4" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "4":
        print("Die Inventarliste wird noch eingebaut.")
    # Bei der Auswahl "5" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "5":
        print("Die Logsuche wird noch eingebaut.")
    # Bei der Auswahl "6" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "6":
        print("Die Ordneranalyse wird noch eingebaut.")
    # Bei der Auswahl "7" wird der eingerückte print()-Befehl ausgeführt.
    elif auswahl == "7":
        print("Der Systemreport wird noch eingebaut.")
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
