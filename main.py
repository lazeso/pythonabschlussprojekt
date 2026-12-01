# Das Wort "print" ist ein fest eingebauter Python-Name.
# Die Funktion print() gibt Text auf dem Bildschirm aus.
print("IT-Support und Systemadmin Diagnose-Tool")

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
        print("Das Erstellen neuer Tickets wird noch eingebaut.")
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
