name = "Bob"  # Das ist ein Objekt der Klasse Str
x = 42 # Objekt der Klasse int
# name[0] = "T" # TypeError: 'str' object does not support item assignment

x.bit_count()
name_gross = name.upper()
print(name_gross)

# String-Methoden, die einen neuen String erzeugen, zb. replace, upper, title
sentence = "the quick brown fox jumps over the lazy dog"

# Variable sentence dem neuen String zuweisen
sentence = sentence.replace("o", "u")
print(sentence)

# String-Methoden, die keinen neuen String erzeugen, sondern zb. Integer, Liste
print("Das u kommt in dem Satz vor:", sentence.count("u"))


# Prüfen, ob eine Zeichenkette mit einem Substring beginnt
if sentence.startswith("the quick") and sentence.endswith("fox"):
    print("Satz beginnt mit the quick oder endet auf fox")

# isdigit (0-9,²), und isdecimal (0-9)
user_eingabe = "7673a"
if user_eingabe.isdigit():
    int(user_eingabe)

# find: einen Substring suchen (-1 nicht gefunden, 0 wäre Index 0)
print("Index, wo quick beginnt:", sentence.find("quick", 5)) # fange ab index 5 an zu suchen

# implizite String-Konkatenation
roman = ("Atlassian verwendet Cookies, um Ihr Surferlebnis zu verbessern," 
        "Analysen und Recherchen durchzuführen sowie Werbung zu betreiben."
        "Akzeptieren Sie alle Cookies, um zu zeigen, dass Sie unserer Verwendung"
        "von Cookies auf Ihrem Gerät zustimmen. ")

# einen String splitten anhand eines Separators
sätze = roman.split(".")
print(type(sätze))

# csv zeile
zeile = "34,Bob,München"
teile = zeile.split(",")