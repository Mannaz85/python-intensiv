"""
Einstieg in objektorientierte Programmierung

Objekte haben Eigenschaften (zb. Methoden oder Attribute)
"""

x = 1  # x ist ein Objekt (Instanz) der Klasse int
print(x.bit_length())
y = int("1")


class House: ...


if x > 32:
    pass

# Zwei Objekte der Klasse Haus gebildet
zwergenhaus = House()  # Instanziierung
lebkuchenhaus = House()

print("Datentyp von int:", type(3))
print("Datentyp von lebkuchenhaus:", type(lebkuchenhaus))

print("Identität von zwergenhaus:", hex(id(zwergenhaus)))
print("Identität von lebkuchenhaus:", hex(id(lebkuchenhaus)))

# dir (Alle Attribute eines Objekts ausgeben)
print(dir(lebkuchenhaus))

# Zugriff auf die Eigenschaft __class__ des lebkuchenhaus
print(lebkuchenhaus.__class__)

# Zugriff auf die Eigenschaft __class__ eines Integers
x = 1
print(x.__class__)

#
# if zwergenhaus is lebkuchenhaus:
if id(zwergenhaus) == id(lebkuchenhaus):
    pass

print("DAtentyp der ...:", type(...))
