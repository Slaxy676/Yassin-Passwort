# Unser erster Secrurity-Check in Python 
passwort = input("Bitte teste ein Password:")
# Wir prüfen die Länge des Passworts
if len (passwort) < 8:
    print ("Alarm: Das Passwort ist zu kurz! (Unter 8 zeichen lil bro) UNSICHER!")
else:
    print ("Sauber wow sigma ! Das Passwort ist sicher und hat genug Zeichen")

