""" 
Die Funktion input() liefert User-Eingaben
TypeCasting: Datentypen in andere Datentypen konvertieren
"""
user_eingabe = input("Bitte die Anzahl an Produkten eingeben:")  # input liefert String
print(type(user_eingabe), user_eingabe.isdigit())
user_eingabe = int(user_eingabe)  # Typecast von String nach int


price = 1.20**2 # ** => hoch 2
total_price = user_eingabe * price
print("Gesamtpreis:", round(total_price, 2))

print("Datentyp von price:", type(price))