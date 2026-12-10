# pip install openpyxl
from openpyxl import load_workbook

workbook = load_workbook("daten.xlsx")
sheet = workbook.active

sheet.append(["Anna", 28])

workbook.save("daten.xlsx")
