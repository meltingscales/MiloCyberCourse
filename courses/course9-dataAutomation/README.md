# course904-pythonExcel: data from spreadsheets with Python

[README](../../README.md) › [Courses](../README.md) › **course904-pythonExcel**

> **Parked while the course is being reorganised** (see the [course list](../README.md)). This was course4-pythonExcel. It still works and is still graded,
> but it is not on the new beginner path. Its items will move into the new data and security automation course (course9-dataAutomation). Item IDs in the grader now start with `p` (e.g. `p4c`).

Most real-world data lives in spreadsheets. Python can read the CSV files Excel and Google Sheets export,
and do in milliseconds what would take an afternoon of clicking.

| Item | Folder | What you do |
|---|---|---|
| 4a | `4a_apples/` | **freebie**: read `stats.py`, run it, change it. csv + statistics modules. |
| 4b | `4b_grades/` | average grades per student and rank them |
| 4c | `4c_access_log/` | "who's attacking my server?": parse a web server log, find the scanner and the password brute-forcer |
| 4d | `4d_auth_log/` | SSH brute-force detector: find the attacker who actually got in, write an incident report |
| 4e | `4e_passwords/` | analyze a (made-up) password breach, then run a dictionary attack on it |
| 4f | `4f_benford/` | Benford's law: catch the employee who invents their expense amounts |
| 4g | `4g_pandas/` | pandas: redo 4b in a few lines, then explore a monster-game stats table |
| 4h | `4h_charts/` | matplotlib: a line chart of grades and a bar chart of attacks per hour |
| 4i | `4i_excel/` | real Excel with openpyxl: read a multi-sheet workbook, write a formatted report with formulas |
| 4j | `4j_cleanup/` | clean a messy sign-up export: names, emails, five date formats, ages, countries, duplicates |
| 4k | `4k_my_data/` | your own data: Spotify listening history (graded on a sample; run it on your real export for fun) |
| 4l | `4l_phishing/` | phishing triage: score emails with rules, then measure precision and recall |

All IPs in the logs come from ranges reserved for documentation (RFC 5737), the bad domains use the reserved
`.example` / `.test` names, and every person, password and artist is made up.
Items mostly stand alone; 4g reuses 4b's CSV and 4h reuses 4b's and 4c's data files (not your code).

```bash
pytest grader/test_course904_python_excel.py
```

Learning: regex playground <https://regex101.com> (pick the Python flavor),
pandas in 10 minutes <https://pandas.pydata.org/docs/user_guide/10min.html>,
Kaggle's free pandas course <https://www.kaggle.com/learn/pandas>,
`csv` module docs <https://docs.python.org/3/library/csv.html>,
`statistics` module docs <https://docs.python.org/3/library/statistics.html>,
*Automate the Boring Stuff*, chapter "Working with CSV Files and JSON Data": <https://automatetheboringstuff.com/>

## Connects to

* [trackF](../trackF-powershell/README.md) F4–F6 do spreadsheet and log jobs in PowerShell; 4a–4d do the same kinds of job in Python.
* 4i's `.xlsx` is a zip of XML files, like F7's `.docx`.
* 4c, 4d and 4l are the Python versions of what [course7](../course7-practicalSecurity/README.md) does by eye.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
