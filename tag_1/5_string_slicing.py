"""
Einen String zerlegen (Substrings)

ABCDE

Die Slice-Notation
string: TestString
# [<first element to include> : <first element to exclude> : <step> ]

a[start:stop]  # beginnt bei Start und endet bei Stop - 1
a[start:]      # beginnt bei Start und nimmt den Rest
a[:stop]       # beginnt bei 0 und endet bei Stop - 1
a[:]           # kopiert ganzen String

"""
s = "AB-CDE-43"
result = s[0] + s[1]  # A + B
print(result)

s = "ABCDEF"
print(s[1:4])

kundennummer = "AB-CDE-43"
if kundennummer[0:2] == "AB":
    print("Kundengruppe A")
else:
    print("Kundengruppe B")


