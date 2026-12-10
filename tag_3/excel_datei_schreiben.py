# pip install openpyxl

from openpyxl import Workbook

workbook = Workbook()
sheet = workbook.active

sheet["A1"] = "Name"
sheet["B1"] = "Alter"

sheet["A2"] = "Max"
sheet["B2"] = 25

sheet["A3"] = "Lisa"
sheet["B3"] = 30

workbook.save("daten.xlsx")
