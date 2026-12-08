"""
Python Integer und arithmetische Operatoren

In Python werden Ganzzahlen als Integer bezeichnet und durch den Datentyp
`int` repräsentiert. Arithmetische Operatoren erlauben mathematische
Berechnungen wie Addition, Subtraktion, Multiplikation und Division.
Hierbei sind auch fortgeschrittene Operatoren wie Modulo oder
Exponentialrechnung verfügbar.

Besonderheiten:
- Integer in Python haben keine feste Größenbeschränkung, sondern nur
  eine Speichergrenze durch die verfügbare Hardware.
- Division mit `/` erzeugt immer einen Fließkommawert (float), selbst
  wenn das Ergebnis mathematisch eine Ganzzahl ist.

Arithmetische Operatoren

x + y   Summe von x und y
x - y   Differenz von x und y
x * y   Produkt von x und y
x / y   Quotient von x und y
x % y   Rest beim Teilen von x durch y*
+x  positives Vorzeichen
-x  negatives Vorzeichen
x ** y  x hoch y
x // y  abgerundeter Quotient von x und y*
Operatoren Precedence (Rangfolge)
https://docs.python.org/3/reference/expressions.html#operator-precedence


Weitere nützliche builtin Funktionen:
- `sum()`: Summiert alle Werte in einer Sequenz.
- `min()`: Gibt den kleinsten Wert einer Sequenz zurück.
- `max()`: Gibt den größten Wert einer Sequenz zurück.
"""
distance_1 = 100
distance_2 = 200
print(type(distance_2))  # <class 'int'>

# Gesamtdistanz (Summe von distance_1 und distance_2)
distance_total = distance_1 + distance_2
print("Gesamtdistanz:", distance_total, "Meter")

# Division: x / y (Ergebnis ist immer eine Fließkommazahl 2.0)
x = 4
y = 2
result = x / y
print("x / y:", result, type(result)) # <class 'float'>


"""
Aufgabe:
Ein Raum bietet Platz für maximal 10 Personen.
Die aktuelle Anzahl der Personen im Raum ist bekannt.

Berechne, wie viele Personen den Raum noch betreten können.
Lege geeignete Variablen und Konstanten an und gib das Ergebnis aus.

Beispiel:
Bei 4 Personen im Raum:
Es können noch 6 Personen den Raum betreten.

Singular, Plural und negative Werte in der Ausgabe können ignoriert
werden.

EVA (Eingabe - Verarbeitung - Ausgabe)
"""
PERSONS_MAX = 10
current_persons = 4
persons = PERSONS_MAX - current_persons
print("Es können noch", persons, "Personen den Raum betreten")

# Floor Division (floor => Abrunden auf nächst kleinere Ganzzahl, z.b. 3.3 auf 3)

x = 8
y = 3
print("8 / 3:", x / y)
print("8 // 3:", x // y)  # wie oft passt etwas wo rein
print("8 % 3: ", x % y)   # wieviel Rest bleibt ürig


"""
Aufgabe:
Eine Halle ist 18 Meter lang. Ein Baumstamm ist 4 Meter lang.

Berechne, wie viele Baumstämme der Länge nach in die Halle passen
und wie viele Meter übrig bleiben.

Nutze Konstanten und Variablen.

Beispiel:
Es passen in die Halle: 4 Baumstämme
Es sind noch 2 Meter übrig.
"""
HALL_LENGTH = 18
trunk_length = 4

total_trunks = HALL_LENGTH // trunk_length
total_rest = HALL_LENGTH % trunk_length

print("Es passen", total_trunks, "in die Halle")
print("Es sind noch", total_rest, "Meter übrig")


# maximaler Wert
print("max:", max(2, 8, 2, 99, 32))