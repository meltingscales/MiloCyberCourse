# course4-pythonExcel: data from spreadsheets with Python

Most real-world data lives in spreadsheets. Python can read the CSV files Excel and Google Sheets export,
and do in milliseconds what would take an afternoon of clicking.

| Item | Folder | What you do |
|---|---|---|
| 4a | `4a_apples/` | **freebie**: read `stats.py`, run it, change it. csv + statistics modules. |
| 4b | `4b_grades/` | average grades per student and rank them |
| 4c | `4c_access_log/` | "who's attacking my server?": parse a web server log, find the scanner and the password brute-forcer |
| 4d | `4d_auth_log/` | SSH brute-force detector: find the attacker who actually got in, write an incident report |
| 4g | `4g_pandas/` | pandas: redo 4b in a few lines, then explore a monster-game stats table |

More items (4e passwords, 4f Benford's law, 4h charts, 4i real Excel, 4j messy data, 4k your own data, 4l phishing) are on the way.
All IPs in the logs come from ranges reserved for documentation (RFC 5737), and every name and password is made up.

```bash
pytest grader/test_course4_python_excel.py
```

Learning: regex playground <https://regex101.com> (pick the Python flavor),
pandas in 10 minutes <https://pandas.pydata.org/docs/user_guide/10min.html>,
Kaggle's free pandas course <https://www.kaggle.com/learn/pandas>,
`csv` module docs <https://docs.python.org/3/library/csv.html>,
`statistics` module docs <https://docs.python.org/3/library/statistics.html>,
*Automate the Boring Stuff*, chapter "Working with CSV Files and JSON Data": <https://automatetheboringstuff.com/>
