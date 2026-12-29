"""9i: real Excel files with openpyxl. Read a multi-sheet workbook, write a formatted report.

CSV is just text. A real .xlsx has several sheets, formulas, fonts, colors, frozen headers...
openpyxl reads and writes all of that. Setup: `pip install openpyxl` (the bootstrap scripts did it).
Tutorial: https://openpyxl.readthedocs.io/en/stable/tutorial.html

`sales.xlsx` has one sheet per quarter (Q1..Q4), columns: rep, region, product, units, unit_price.
Open it in Excel / LibreOffice / Google Sheets first and look around.

You'll write `report.xlsx` with ONE sheet named "Summary", laid out exactly like this:

    |   A          |  B     |  C     |  D     |  E     |  F              |
  1 | Rep          | Q1     | Q2     | Q3     | Q4     | Total           |   <- header row: bold font
  2 | Avery Chen   | 1234.5 | ...    | ...    | ...    | =SUM(B2:E2)     |   <- one row per rep, A-Z
  ...
  N | Total        | =SUM(B2:B8) ...                   | =SUM(F2:F8)     |   <- last row: bold, column sums

  * B..E: that rep's revenue (units * unit_price, summed) for the quarter, rounded to 2 decimals (0 if none)
  * F and the Total row are FORMULAS (strings starting with "="), so Excel recalculates them if someone edits a number
  * number format "#,##0.00" on every number/formula cell in B..F (shows 1,234.50)
  * a rep whose total is at least TARGET gets their name cell (column A) filled green: PatternFill("solid", fgColor=GREEN)
  * freeze the header row: ws.freeze_panes = "A2"
  * column A wide enough for names: ws.column_dimensions["A"].width = 16

Expected output of `python excel_report.py`:
    wrote report.xlsx: 7 reps
      Avery Chen     20,592.94  <- hit target
      Casey Moreau   15,882.64
      Jordan Patel   16,474.83
      Morgan Silva   20,081.75  <- hit target
      Quinn Larsen   12,535.70
      Riley Novak     8,864.50
      Sam Okafor      6,665.54
"""
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

HERE = Path(__file__).parent
QUARTERS = ["Q1", "Q2", "Q3", "Q4"]
TARGET = 18000
GREEN = "C6EFCE"  # Excel's own "Good" cell color


def load_sales(path: Path) -> list[dict]:
    """Every data row of every sheet: [{"quarter": sheet name, "rep", "region", "product", "units", "unit_price"}, ...]

    Sheets in workbook order, rows top to bottom, skipping each sheet's header row.
    Hint: wb = load_workbook(path); for ws in wb.worksheets: for row in ws.iter_rows(min_row=2, values_only=True): ...
    """
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")


def revenue_table(rows: list[dict]) -> dict[str, dict[str, float]]:
    """{rep: {"Q1": revenue, "Q2": ..., "Q3": ..., "Q4": ...}} with every quarter present (0 if no sales),
    each value rounded to 2 decimals."""
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")


def write_report(table: dict[str, dict[str, float]], out_path: Path) -> None:
    """Write the Summary workbook described at the top of this file to out_path."""
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    table = revenue_table(load_sales(HERE / "sales.xlsx"))
    write_report(table, HERE / "report.xlsx")
    print(f"wrote report.xlsx: {len(table)} reps")
    for rep in sorted(table):
        total = round(sum(table[rep].values()), 2)
        flag = "  <- hit target" if total >= TARGET else ""
        print(f"  {rep:13} {total:>10,.2f}{flag}")


if __name__ == "__main__":
    main()
