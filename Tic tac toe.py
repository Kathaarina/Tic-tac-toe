# Tic Tac Toe mit Hilfe einer mehrdimensionalen Liste 

# Abfrage der Spielernamen
spieler_1 = input(f"Spieler 1 gib hier deinen Namen ein: ") # = "X"
spieler_2 = input(f"Spieler 2 gib hier deinen Namen ein: ") # = "O"

print("\n""Viel Spaß beim Tic tac toe spielen!""\n")

# Mehrdimensionale Liste:
# spielfeld = 
# spielfeld[0] 
# spielfeld[1] 
# spielfeld[2]
spielfeld = [[" "," "," "],[" "," "," "],[" "," "," "]]

spieler = [spieler_1, spieler_2]
zeichen = ["X", "O"]
aktueller_spieler = 0

while True:
    for i in range(3):
        print(" " + " | ".join(spielfeld[i])) # [i] steht für eune Zeile, .join() verbindet alles
        if i < 2:
            print("---+---+---")
    
    # Abfrage Zeile und Spalte mit robuster Eingabe 
    while True:
        try:
            zeile = int(input(f"{spieler[aktueller_spieler]} gib hier ein, in welcher Zeile dein {zeichen[aktueller_spieler]} setzen möchtest (Zeile 1-3): "))
            if zeile >3 or zeile <1:
                print("Es sind nur die Zeilen 1-3 gültig!")
                continue
            break
        except ValueError:
            print("Es sind nur die Zeilen 1-3 gültig!")


    while True:
        try:
            spalte = int(input(f"{spieler[aktueller_spieler]} gib hier ein in welche Spalte du dein {zeichen[aktueller_spieler]} setzen möchtest (Spalte 1-3): "))
            if spalte >3 or spalte <1:
                print("\nEs sind nur die Spalten 1-3 gültig!")
                continue
            break
        except ValueError:
            print("Es sind nur die Spalten 1-3 gültig!")

    # Prüfen, ob Feld schon belegt ist
    if spielfeld[zeile-1][spalte-1] != " ":
        print("\nDieses Feld ist schon belegt, suche dir eine andere Stelle aus!")
        continue

    # Eingabe des Nutzers zu Liste hinzufügen (immer -1 weil Python bei 0 anfängt zu zählen)
    spielfeld[zeile-1][spalte-1] = zeichen[aktueller_spieler]

    reihe = zeichen[aktueller_spieler]

    # Prüfen ob es 3 gleiche in einer Zeile gibt
    for i in range(3):
        if spielfeld[i][0] == spielfeld[i][1] == spielfeld[i][2] == reihe:
            print(f"Herzlichen Glückwunsch {spieler[aktueller_spieler]}! Du hast gewonnen!")
            break
    
    # Prüfen ob es 3 gleiche in einer Spalte gibt
    for i in range(3):
        if spielfeld[0][i] == spielfeld[1][i] == spielfeld[2][i] == reihe:
            print(f"Herzlichen Glückwunsch {spieler[aktueller_spieler]}! Du hast gewonnen!")
            break

    # Prüfen ob es 3 gleiche in einer Diagonalen gibt
    if spielfeld[0][0] == spielfeld[1][1] == spielfeld[2][2] == reihe:
        print(f"Herzlichen Glückwunsch {spieler[aktueller_spieler]}! Du hast gewonnen!")
        break

    if spielfeld[0][2] == spielfeld [1][1] == spielfeld [2][0] == reihe:
        print(f"Herzlichen Glückwunsch {spieler[aktueller_spieler]}! Du hast gewonnen!")
        break
    if " " not in spielfeld[0] + spielfeld[1] + spielfeld[2]:
        print("Unentschieden!")
        break

    # Spieler wechseln (immer abwechselnd 0 und 1)
    aktueller_spieler = 1 - aktueller_spieler








# eingabe spielernamen
# ausgabe spielfeld
# eingabe zeile/spalte
# eintrag in liste
# ausgabe liste
# prüfen ob 3 in einer reihe (senkrecht,wagerecht,diagonal)
# alles in einer schleife verbauen 