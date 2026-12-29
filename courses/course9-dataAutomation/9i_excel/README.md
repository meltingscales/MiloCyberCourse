# 9i: Real Excel files

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9i: real Excel files**

**Time:** 60–100 min · **Before you start:** [9h: charts](../9h_charts/README.md)

**Ready?** Can you make a dictionary that has a dictionary for each person in it? If not, reread [5n](../../course5-pythonFromZero/5n_dictionaries/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9h: which chart fits the question "how did it change over time", and which one "how much is it for each of these"?
   <details><summary>Answer</summary>Lines for a change over time, bars for amounts of separate things.</details>
2. From 9a: what is a CSV file, and what can't it do that a real Excel file can?
   <details><summary>Answer</summary>A table in plain text, one row per line. It has no sheets, colors or formulas.</details>
3. From 7b: why is an Office file in a mail a risk, even if it's only a spreadsheet?
   <details><summary>Answer</summary>It can have macros in it: small programs that start when somebody allows them.</details>

## Why it matters
Your boss doesn't open a terminal. The result of your work has to be a file that others can open, sort and check. And a lot of the data that you need sits in workbooks with a sheet for every month.

## You will be able to
- read all sheets of a workbook
- write a workbook with formulas, formats and colors
- say when a formula is calculated, and by whom

## New words
- **[workbook and sheet](../../course0-computerFoundations/GLOSSARY.md#workbook)**: an Excel file, and one of the pages in it.
- **[formula](../../course0-computerFoundations/GLOSSARY.md#formula)**: a cell that calculates its value from other cells. It starts with <code>=</code>.

## The idea

A CSV is one table in plain text. A real `.xlsx` has several sheets, with formulas, fonts and colors. (Inside, it's a zip file with text files in it. Make a copy, rename it to `.zip`, and look.) The package `openpyxl` reads and writes it, without Excel.

**1. Workbook, sheet, cell.** That's how the file is built, and so are the objects in Python:

![A sheet with the columns A to D and three rows. Cell C2 is yellow. The last column has formulas like =SUM(B2:C2)](sheet.svg)

In words: the workbook (`wb`) has sheets (`ws`), a sheet has cells, and each cell has an address like in Excel: column letter, then row number. `ws.append([...])` puts a whole row at the bottom. Row 1 has the headings, so the data begins in row 2.

**2. Reading.** Go through all sheets, and through the rows of each one:

```python
wb = load_workbook(path)
for ws in wb.worksheets:
    for name, mon, tue in ws.iter_rows(min_row=2, values_only=True):
        ...
```

`min_row=2` skips the headings. `values_only=True` gives you the values, and not the cells with their colors. Each row is a tuple, and you can take it apart directly in the `for` (5o). The name of the sheet is `ws.title`; here, it often holds information that isn't in the rows, like the quarter.

**3. A formula is text.** If the text of a cell starts with `=`, Excel calculates it when somebody opens the file. Python doesn't: when you read it again, you get `=SUM(B2:C2)`, and not the sum. The row number is different in each row, so build the text with an f-string: `f"=SUM(B{row}:C{row})"`.

Why not write the finished number? Because somebody corrects a value next week, and then the sum is right by itself.

⚠️ That also works against you. If a text from a stranger (a name from a web form) starts with `=`, it becomes a formula in somebody's Excel. In 9n you'll put a `'` in front of such texts.

**4. Formats are for people.** They don't change the value:

| | |
|---|---|
| `cell.font = Font(bold=True)` | bold |
| `cell.fill = PatternFill("solid", fgColor="FFF2CC")` | a background color, written in hex |
| `cell.number_format = "#,##0.00"` | shows 1234.5 as 1,234.50 |
| `ws.freeze_panes = "A2"` | row 1 stays visible when you scroll |
| `ws.column_dimensions["A"].width = 16` | a wider column |

`ws[1]` is all cells of row 1, so one short loop makes the headings bold.

## Demo

**Where:** this lesson's folder. **Goal:** write a workbook, and see what comes back when you read it. Run `py demo.py`. **You should see:**

```text
wrote demo.xlsx
sheet: Hours
  Mia 6 9 =SUM(B2:C2)
  Tom 8 7.5 =SUM(B3:C3)
```

Now open `demo.xlsx` in Excel or LibreOffice. There, the last column shows 15 and 15.5. Change a number, and watch the sum. Then leave the file open, and run `py demo.py` once more. On Windows you get a `PermissionError`: Excel locks a file while it's open. Close it, and it works again.

## More examples

Skip these if you like. Every program writes its own small workbook, and you can open it afterwards.

**1. Several sheets.** One for each floor:

```python
from openpyxl import Workbook, load_workbook

wb = Workbook()
ws = wb.active
ws.title = "Floor 1"
ws.append(["device", "year"])
ws.append(["printer", 2019])
ws = wb.create_sheet("Floor 2")
ws.append(["device", "year"])
ws.append(["scanner", 2023])
ws.append(["router", 2017])
wb.save("floors.xlsx")

for ws in load_workbook("floors.xlsx").worksheets:
    for device, year in ws.iter_rows(min_row=2, values_only=True):
        print(ws.title, device, year)
```

```text
Floor 1 printer 2019
Floor 2 scanner 2023
Floor 2 router 2017
```

A new workbook already has one sheet, `wb.active`. You make the others with `create_sheet`. The floor isn't in any row, so it has to come from `ws.title`.

**2. The headings are in the way.** Without `min_row=2`, the first row is a row like all the others:

```python
from openpyxl import Workbook

ws = Workbook().active
ws.append(["device", "pages"])
ws.append(["printer", 120])
ws.append(["copier", 80])
print([pages for device, pages in ws.iter_rows(values_only=True)])
print(sum(pages for device, pages in ws.iter_rows(min_row=2, values_only=True)))
```

```text
['pages', 120, 80]
200
```

`sum` over the first list would stop with a `TypeError`: you can't add the word "pages" to a number.

**3. One row off.** Each formula should be about its *own* row. `enumerate` counts along, but where does it begin?

```python
names = ["mia", "tom"]
for row, name in enumerate(names, start=1):
    print(row, name, f"=B{row}+C{row}")
for row, name in enumerate(names, start=2):
    print(row, name, f"=B{row}+C{row}")
```

```text
1 mia =B1+C1
2 tom =B2+C2
2 mia =B2+C2
3 tom =B3+C3
```

Row 1 has the headings. So with `start=1`, Mia's formula adds up two headings, and Tom gets Mia's sum. The file opens without any complaint. That's why you should check one formula in Excel by hand.

**4. A prettier number is the same number.** The format changes what people see, and nothing else:

```python
from openpyxl import Workbook

ws = Workbook().active
ws.append([0.0349])
cell = ws["A1"]
cell.number_format = "0.0%"
print(cell.value, cell.number_format)
```

```text
0.0349 0.0%
```

Excel shows `3.5%`. The cell still has 0.0349, and formulas calculate with that. So you don't need to round before you write.

**5. Now you.** You write the formula `=SUM(B2:B4)` with Python, save, and read the file again with `load_workbook`. You want to print the sum. What do you get, and what can you do?

<details><summary>Answer</summary>

You get the text `=SUM(B2:B4)`. Nobody has calculated it yet: Excel does that when somebody opens the file. If your program needs the sum itself, it reads the three values, and adds them up with `sum(...)`.

</details>

## Your turn

[`sales.xlsx`](sales.xlsx) has one sheet for each quarter. Open it first and look around, then close it without saving.

In [`excel_report.py`](excel_report.py) you write the three functions. The exact layout of the report is at the top of the file; read it twice before you start.

1. `load_sales`: all rows of all sheets, with the name of the sheet as `quarter`.
2. `revenue_table`: a dictionary for each person, with all four quarters in it. Start each person with zeros, because somebody may have sold nothing in a quarter.
3. `write_report`: headings, one row per person, the row with the totals, then the formats.

Run `py excel_report.py`, and open `report.xlsx`. Would you hand it to somebody? Close it, and check: `py check.py 9i`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `PermissionError: [Errno 13] ... 'report.xlsx'` | the file is open in Excel | close it there, and run the program again |
| `ModuleNotFoundError: No module named 'openpyxl'` | the package isn't installed for this Python | `py -m pip install -r requirements.txt` in the main course folder |
| the sum is one row too low or too high | the headings are row 1, so person number 1 is in row 2 | `enumerate(..., start=2)` |
| `KeyError: 'Q3'` | this person has no sales in that quarter | begin with `{"Q1": 0, "Q2": 0, "Q3": 0, "Q4": 0}` |
| the report has a sheet called `Sheet` | a new workbook already has one | take `wb.active` and change its `title` |

If you've been at this for more than 200 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9i`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You wrote `=SUM(B2:B8)` into a cell with Python. A colleague reads the file with another Python program, and complains that there's no number. What happened?

<details><summary>One good answer</summary>Python wrote only the text of the formula. The number is calculated when a spreadsheet program opens the file, and is saved with it. Until somebody has done that, there's nothing but the formula. If another program has to read the result, write the number, or a CSV.</details>

## Stop point
✅ Good place to stop, or carry on with [9j: cleaning up messy data](../9j_cleanup/README.md).

## Optional challenge
Add a second sheet to the report, with the revenue per region. (Not graded.)

---
← [9h: charts](../9h_charts/README.md) · Next: **[9j: cleaning up messy data →](../9j_cleanup/README.md)**
