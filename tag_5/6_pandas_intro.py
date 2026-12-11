"""
Pandas: Tabellenkalkulation in Python

pip install matplotlib
pip install pandas
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).parent

df = pd.read_csv(BASE_DIR / "products.csv")
print(df.describe())


# Namen ausgeben
print(df.name.describe())
print(df.name)

print("Zeige nur Produkte über 100 Euro")
result = df[df.price > 100]
# print(df.price > 100)
print(result)

# Neue Spalte total erzeugen aus dem Produkt von price und stock je Datensatz
df["total"] = df.price * df.stock
print(df.total)  # Series (benannter Vektor)

# neue Spalte mit Defaultwert False
df["neu"] = False
print(df)

# Nur zwei Spalten ausgeben
print("Spalte Name und Total:")
print(df[["name", "total"]])  # Dataframe (Spalten und Zeilen)

# Mittelwert von einer Spalte berechnen
durchschnittspreis = df.price.mean()
print(durchschnittspreis)

# Aggregat: Durchschnittspreis jeder Kategorie
print(df.groupby("category")["price"].mean())

# pip install matplotlib
df.plot(kind="bar")
plt.title("Toller Plot")

plt.show()


df.to_csv(BASE_DIR / "products_neu.csv", index=False)
