# Hier mache ich Refactoring und Anpassung des bestehenden Codes für Stemlit
# Streamlit-Bibliothek importieren
import streamlit as st

# Programm starten in  Terminal schreiben: python -m streamlit run app.py

#Sprache auswählen
# sprache =st.selectbox("Language", ["German", "English", "Russian"])

# Begrüßung in der ausgewählten Sprache könnte so aussehen aber authomatische übersetzung jetzt kompliziert weil mann muss Google translation API installieren
# if sprache == "German":
    # st.title("Willkommen bei Task Compass!")

# elif sprache == "English":
    # st.title("Welcome to Task Compass!")

# elif sprache == "Russian":
    # st.title("Добро пожаловать в Task Compass!")


#Titel der anwendung anzeigen = das ist Hauptüberschrift ohne Design
# st.title("Willkommen bei Task Compass!")
# Unterüberschrift
#st.subheader("Dein interaktiver Workshop für Selbstorganisation.")
# st.write()
# st.write("Hier lernst du,deine Aufgben sinnvoll zu planen,\nzu strukturieren und effizient zu organisieren.")
# "\n" - Zeilenumbruch
# Beschreibung
# st.write("So behältst du den Überblick und bekommst den Kopf frei.")
# st.write()
# st.write("Wir arbeitenmit GTD-Methode (Getting Things Done).")
# st.write ("Schritt für Schritt bringen wir Ordnung in deine Aufgaben.")
# st.write()
# st.write("Bist du bereit? dann lass uns starten!")


# Gestaltung des Willkommensbereichs
st.markdown("""
<div style="background-color: #e8f3ec; padding: 25px; border-radius: 12px; margin-bottom: 20px; color: #246b48;">
<h1>🧭 Willkommen bei Task Compass!</h1>
<h3>Dein interaktiver Workshop für Selbstorganisation.</h3>
<p>Hier lernst du, deine Aufgaben sinnvoll zu planen,zu strukturieren und effizient zu organisieren.</p>
</div>
""", unsafe_allow_html=True)

# Wichtige Information hervorheben
st.info("So behältst du den Überblick und bekommst den Kopf frei.", icon=":material/info:")

# Einführung in die GTD-Methode
st.write("Wir arbeiten mit der GTD-Methode (Getting Things Done).")

st.write("Schritt für Schritt bringen wir Ordnung in deine Aufgaben.")

st.markdown("**Bist du bereit? Dann lass uns starten!**")
st.write()

# Eingabefeld für eine Aufgabe
# Den Namen des Benutzers abfragen

name =st.text_input("Wie heißt du? ")
if name:
    st.write("Hallo", name, "! Schön, dass du da bist.")

    # Einführung in den ersten Schritt: Inbox - Eine Aufgabe erfassen

    st.write()
    st.subheader("Schritt 1: Inbox - Sammeln")
    st.write("Unser Kopf ist zum Denken da, nicht zum schpeichern von Aufgaben.")
    st.write("Schreibe alles auf, was dich gerade beschäftigt.")
    st.write()
    st.write()
    # Eine Aufgabe erfassen
    # Die Variable "aufgabe" speichert den Text, den der Benutzer eingibt.

    aufgabe =st.text_input("Was beschäftigt dich gerade? ")
    if aufgabe:
        st.write("dein Inbox-Eintrag: ", aufgabe)

        # Schritt 2 - Klären: Die Aufgabe analysieren
        st.subheader("Schritt 2: Klären")
        st.write("Jetzt schauen wir uns deinen Eintrag genauer an.")

        antwort = st.radio("Must du damit etwas tun? ", ["ja", "nein"], index=None)

        if antwort == "ja":
            st.write("Es besteht Handlungsbedarf.")
            # Prüfen, wer die aufgabe erledigen soll
            antwort2 = st.radio("Muss du diese Aufgabe selbst erledigen? ", ["ja", "nein"], index=None)
            if antwort2 == "ja":
                st.write("Du bist für diese Aufgabe verantwortlich.")

                # zeitpunkt der aufgabe klären
                antwort3 = st.radio("Musst du diese Aufgabe diese Woche erledigen? ", ["ja", "nein"], index=None)
                if antwort3 == "ja":
                    st.write("Die Aufgabe steht zeitnah an.")

                    # Prüfen, ob die Aufgabe ein Projekt ist
                    antwort5 = st.radio("Besteht die Aufgabe aus meheren schritten? ", ["ja", "nein"], index=None)

                    if antwort5 == "ja":
                        st.subheader("Liste: Projekte")
                        st.write("Teile dein Projekt in kleinere Aufgaben auf.")
                        st.write("Definiere den ersten konkreten Schritt.")

                        # Den nächsten schritt erfassen
                        naechster_schritt = st.text_input("Was ist dein nächster konkreter Schritt?")

                        # prüfen, ob ein schritt eingegeben wurde
                        if naechster_schritt:
                            st.success("Dein Projekt wurde identifiziert.")
                            st.write("Dein Projekt:", aufgabe)
                            st.write("Dein nächster schritt:", naechster_schritt)

                            st.subheader("Dein Kopf ist jetzt ein stück freier!")

                            st.write("Du hast dein Projekt in eine konkrete Handlung übersetzt.")
                            st.write("kläre jetzt deinen nächsten Schritt mit Task Compass.")
                    elif antwort5 == "nein":
                        st.write("Es handelt sich um eine einzelne Aufgabe.")

                        # Die 2-Minuten_Regel
                        antwort6 = st.radio("Kannst du die Aufgabe in maximal 2 minuten erledigen? ", ["ja", "nein"], index=None)

                        if antwort6 == "ja":
                            st.write("Erledige die Aufgabe sofort!")
                            st.write("Nach der Erledigung gehört sie in die Liste: Done")
                        elif antwort6 == "nein":
                            st.write("Liste: Backlog")
                            st.write("Plane diese Aufgabe als nächste Aktion ein.")
                elif antwort3 == "nein":
                    st.write("Die Aufgabe kann für später eingeplant werden.")
                    # Prüfen ob ein festen Termin gibt
                    antwort4 = st.radio("gibt es einen festen Termin? ", ["ja", "nein"], index=None)

                    if antwort4 == "ja":
                        st.write("Liste: Kalender")
                        st.write("Trage die Aufgabe in deinen Kalender ein.")
                    elif antwort4 == "nein":
                        st.write("Liste: Irgendwann / Vielleicht")
                        st.write("Du kannst später auf diese Aufgabe zurückkommen.")
            elif antwort2 == "nein":
                st.write("Du kannst diese Aufgabe delegieren.")
                st.write("Liste: Warten auf")
        elif antwort == "nein":
            st.write("Es ist keine Aktion erforderlich.")

            # Prüfen, ob die information nützlich ist
            antwort7 = st.radio("Ist diese Information nützlich? ", ["ja", "nein"], index=None)

            if antwort7 == "ja":

                #Zwischen Ideen und Referenzmaterial unterscheiden
                antwort8 = st.radio("Handelt es sich um eine Idee? ", ["ja", "nein"], index=None)

                if antwort8 == "ja":
                    st.write("Liste: Ideen")
                    st.write("Beware deine Idee für später auf.")
                elif antwort8 == "nein":
                    st.write("Liste: Referenzmaterial")
                    st.write("Speichere die Information zum nachschlagen.")

            elif antwort7 =="nein":
                st.write("Papierkorb")
                st.write("Du kannst diese Information löschen.")
#visualisierung des algorithmus
st.divider()
st.header("Unser Entscheidungsweg")    
st.image("gtd_schema.png")   
st.caption("Task Compass - GTD-Algorithmus")         
