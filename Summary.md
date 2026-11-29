# Project Summary

## Overview of the Project
The **Student Attendance & Performance Tracker** is a Python application built using **Pandas** and **Matplotlib** to automate the tracking and analysis of student attendance and academic performance from a CSV file (`students.csv`).

Instead of manually calculating attendance percentages and checking passing criteria in spreadsheets, the program:
- Loads and validates student records from `students.csv`
- Calculates each student's `Attendance_Percentage`
- Identifies academically **At Risk** students (`Attendance_Percentage < 75%` or `Marks < 40`)
- Provides a menu-driven console interface for viewing individual reports, class-wide summary metrics, and visual charts (a Bar Chart of attendance percentages and a Scatter Plot of attendance vs. marks with threshold lines)

---

## Difficulties Faced and How They Were Solved

### 1. Handling Dirty, Missing, or Logically Invalid CSV Data
- **Problem:** Real-world CSV inputs can contain blank student names, non-numeric text (e.g., `"abc"` or missing values producing `NaN`), zero or negative `Classes_Held` (causing `ZeroDivisionError`), `Classes_Attended > Classes_Held` (over 100% attendance), or marks outside `0–100`.
- **Solution:** Used `pd.to_numeric(..., errors="coerce")` to safely convert numeric columns without crashing, and implemented row-by-row validation inside `load_data()` to print descriptive skip messages (e.g., `Row 1 skipped: attended (45) cannot exceed held (40).`) and retain only valid rows. If zero valid rows remain, the program prints `No valid data to analyse.` and exits cleanly.

### 2. Missing File or Missing Required Columns
- **Problem:** Running the script when `students.csv` is absent or missing expected headers would raise unhandled `FileNotFoundError` or `KeyError` exceptions.
- **Solution:** Wrapped `pd.read_csv()` in a `try/except` block handling `FileNotFoundError` and general read errors, and verified the presence of all required columns (`Name`, `Classes_Held`, `Classes_Attended`, `Marks`) before processing.

### 3. Clear Classification When Multiple Risk Factors Apply
- **Problem:** A student may fail either the attendance threshold (`< 75%`), the marks threshold (`< 40`), or both simultaneously, and boundary values (`75.00%` attendance, `40` marks) must not be falsely flagged.
- **Solution:** Applied strict `<` comparisons in `analyse_data()` and built a dynamic `reasons` list in `generate_report()` joined by `" and "` so the exact cause(s) are displayed clearly.

### 4. Python Environment / Dependency Mismatch (`ModuleNotFoundError`)
- **Problem:** When running the script in the VS Code terminal with a Python 3.13 interpreter that lacked third-party packages, execution failed with `ModuleNotFoundError: No module named 'pandas'`.
- **Solution:** Installed `pandas` and `matplotlib` into the active Python 3.13 environment and verified end-to-end execution including `tkinter` (`tkagg`) chart rendering.

---

## Working Test Case Screenshots

All test case screenshots are stored in the [`Testcases`](Testcases/) folder.

### Test Case 01 — Standard Valid Dataset (Report View)
Verifies correct percentage calculation and `OK` / `At Risk` classification for `Aman` (`90.00%`, `80` marks -> `OK`), `Riya` (`70.00%`, `65` marks -> `At Risk (attendance below 75%)`), and `Karan` (`75.00%`, `35` marks -> `At Risk (marks below 40)`).

![Testcase 01](Testcases/Testcase%2001.png)

### Test Case 02 — Boundary Threshold Check (`75.00%` Attendance & `40` Marks)
Verifies that exact boundary values (`Neha`: `75.00%` attendance and `40` marks) are classified as `OK`.

![Testcase 02](Testcases/Testcase%2002.png)

### Test Case 03 — Invalid CSV Row Validation
Verifies that rows with `Classes_Attended > Classes_Held` or invalid/non-numeric `Marks` (`nan`) are skipped with clear diagnostic messages and safe termination (`No valid data to analyse.`).

![Testcase 03](Testcases/Testcase%2003.png)

### Test Case 04 — Summary & Data Visualization Charts
Verifies rendering of the **Student Attendance Percentage** bar chart (with `75% Attendance` threshold line) and the **Attendance vs Marks** scatter plot (with `75% Attendance` and `40 Marks` threshold lines).

![Testcase 04](Testcases/Testcase%2004.png)
