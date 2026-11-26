print("Willkommen bei Task Compass!")
print("Dein interaktiver Workshop für Selbstorganisation.")
print()
print("Hier lernst du,deine Aufgben sinnvoll zu planen,\nzu strukturieren und effizient zu organisieren.")
# "\n" - Zeilenumbruch
print("So behältst du den Überblick und bekommst den Kopf frei.")
print()
print("Wir arbeitenmit GTD-Methode (Getting Things Done).")
print ("Schritt für Schritt bringen wir Ordnung in deine Aufgaben.")
print()
print("Bist du bereit? dann lass uns starten!")
print()
# Den Namen des Benutzers abfragen

name = input("Wie heißt du? ")
print("Hallo", name, "! Schön, dass du da bist.")

# Einführung in den ersten Schritt: Inbox - Eine Aufgabe erfassen

print()
print("Schritt 1: Inbox - Sammeln")
print("Unser kopf ist zum Denken da, nicht zum schpeichern von Aufgaben.")
print("Schreibe alles auf, was dich gerade beschäftigt.")
print()
print()
# Eine Aufgabe erfassen

aufgabe = input("Was beschäftigt dich gerade? ")
print("dein Inbox-Eintrag: ", aufgabe)

# Schritt 2 - Klären: Die Aufgabe analysieren
print("Schritt 2: Klären")
print("Jetzt schauen wir uns deinen Eintrag genauer an.")

antwort = input("must du damit etwas tun? (ja/nein): ")

if antwort == "ja":
    print("Es besteht Handlungsbedarf.")
    # Prüfen, wer die aufgabe erledigen soll
    antwort2 = input("Muss du diese aufgabe selbst erledigen? (ja/nein): ")
    if antwort2 == "ja":
        print("Du bist für diese Aufgabe verantwortlich.")

        # zeitpunkt der aufgabe klären
        antwort3 = input("Musst du diese aufgabe diese Woche erledigen? (ja/nein): ")
        if antwort3 == "ja":
            print("Die aufgabe steht zeitnah an.")

            # Prüfen, ob die Aufgabe ein Projekt ist
            antwort5 = input("Besteht die Aufgabe aus meheren schritten? (ja/nein): ")

            if antwort5 == "ja":
                print("Liste: Projekte")
                print("Teile dein Projekt in kleinere Aufgaben auf.")
                print("Definiere den ersten konkreten Schritt.")
            else:
                print("Es handelt sich um eine einzelne Aufgabe.")

                # Die 2-Minuten_Regel
                antwort6 = input("Kannst du die aufgabe inmaximal 2 minuten erledigen? (ja/nein): ")

                if antwort6 == "ja":
                    print("Erledige die Aufgabe sofort!")
                    print("Nach der Erledigung gehört sie in die Liste: Done")
                else:
                    print("Liste: Backlog")
                    print("Plane diese Aufgabe als nächste Aktion ein.")
        else:
            print("Die Aufgabe kann für später eingeplant werden.")
            # Prüfen ob ein festen Termin gibt
            antwort4 = input("gibt es einen festen Termin? (ja/nein): ")

            if antwort4 == "ja":
                print("Liste: Kalender")
                print("Trage die Aufgabe in deinen Kalender ein.")
            else:
                print("Liste: Irgendwann / Vielleicht")
                print("du kannst später auf diese Aufgabe zurückkommen.")
    else:
        print("Du kannst diese Aufgabe delegieren.")
        print("Liste: Warten auf")
else:
    print("Es ist keine Aktion erforderlich.")

    # Prüfen, ob die information nützlich ist
    antwort7 = input("Ist diese Information nützlich? (ja/nein): ")

    if antwort7 == "ja":

        #Zwischen Ideen und Referenzmaterial unterscheiden
        antwort8 = input("Handelt es sich um eine Idee? (ja/nein): ")

        if antwort8 == "ja":
            print("Liste: Ideen")
            print("Beware deine Idee für später auf.")
        else:
            print("Liste: Referenzmaterial")
            print("Speichere die Information zum nachschlagen.")

    else:
        print("Papierkorb")
        print("Du kannst diese Information löschen.")
