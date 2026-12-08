"""
DOCSTRING 
Datentyp String
"""

# String Literal
user_name = "Bob"
print("Datentyp von user_name:", type(user_name))

# Mehrzeilinger String
addresse = """ 
CMT
Hansastraße 32
83432 München
"""
print(addresse)

print("a\\nb")
print(r"a\nb") # besser in Python den r-String nehmen, um Escape-Sequenzen zu ignorieren

# Länge eines Strings (len ermittelt die anzahl der Elemente einer Strings)
print("Länge von user_name:", len(user_name))

# Zwei Emojis haben die Länge 2
emoji = "🎯🎯"
print("Länge von emoji:", len(emoji))
print("Unicode Codepoint von a:", ord("🎯"))
print("Zeichen von Codepoint 1672", chr(1672))

# Zugreifen auf ein Element des Strings via Index-Operator
user_name = "Bob"
print("Erstes Zeichen von user_name:", user_name[0])

# Prüfen, ob der Index vorhanden ist
index = 2
if len(user_name) > index:
    print(user_name[index])

# Negative Zählung von hinten
print(user_name[len(user_name) -1])

print(user_name[0])
# In Python nutzt man negativen Index
print(user_name[-1])