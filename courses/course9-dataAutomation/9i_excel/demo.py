"""9i demo: writes demo.xlsx, a small table of working hours, and reads it again.

Run it from this folder:  py demo.py   Then open demo.xlsx in Excel, and close it before you run this again.
"""
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

HERE = Path(__file__).parent
HOURS = {"Tom": {"Mon": 8, "Tue": 7.5}, "Mia": {"Mon": 6, "Tue": 9}}

# Part 1: write
wb = Workbook()
ws = wb.active                     # a new workbook has one sheet
ws.title = "Hours"
ws.append(["Name", "Mon", "Tue", "Sum"])
for row, name in enumerate(sorted(HOURS), start=2):
    ws.append([name, HOURS[name]["Mon"], HOURS[name]["Tue"], f"=SUM(B{row}:C{row})"])

# Part 2: make it look good
for cell in ws[1]:                 # all cells of row 1
    cell.font = Font(bold=True)
ws["C2"].fill = PatternFill("solid", fgColor="FFF2CC")
ws["D2"].number_format = "0.00"
ws.freeze_panes = "A2"             # everything above A2 stays when you scroll
ws.column_dimensions["A"].width = 12
wb.save(HERE / "demo.xlsx")
print("wrote demo.xlsx")

# Part 3: read it again
wb = load_workbook(HERE / "demo.xlsx")
for ws in wb.worksheets:
    print("sheet:", ws.title)
    for name, mon, tue, total in ws.iter_rows(min_row=2, values_only=True):
        print(" ", name, mon, tue, total)
