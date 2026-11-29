# Student Attendance & Performance Tracker

## Student Information
- **Project Title:** Student Attendance & Performance Tracker
- **Name:** Kamlesh Kumar
- **Class / Section:** B.Tech CSE (AI & ML) *(add your section if applicable)*
- **Roll / REF No.:** `RU-26-00164` (PS No.: `38`)
- **Course:** Programming Fundamentals and Logic Building Using Python (Session: 2026–27)

---

## Repository Overview
This repository contains a Python-based command-line analytics tool that reads student attendance and marks data from a CSV file, validates the records, identifies academically **At Risk** students, generates console reports and class summaries, and visualizes trends with Matplotlib charts.

### Repository Contents
- `attendance_and_performance_tracker.py` — Main Python application (`load_data`, `analyse_data`, `generate_report`, `show_summary`, `main`)
- `students.csv` — Sample input dataset with student attendance and marks
- `Testcases/` — Screenshots of executed test cases (`Testcase 01.png` – `Testcase 04.png`)
- `Student_Attendance_and_Performance_Tracker_Project_Report.docx` — Full project report
- `README.md` — Repository overview and usage guide
- `Summary.md` — Project summary, challenges solved, and test case screenshots

---

## What the Project Does
1. **Loads & Validates CSV Data (`load_data`)**: Reads `students.csv`, checks required columns (`Name`, `Classes_Held`, `Classes_Attended`, `Marks`), converts numeric columns safely, and skips invalid rows (empty names, non-numeric entries, `Classes_Held <= 0`, `Classes_Attended < 0`, `Classes_Attended > Classes_Held`, or `Marks` outside `0–100`).
2. **Calculates Attendance & Risk Status (`analyse_data`)**: Computes `Attendance_Percentage = (Classes_Attended / Classes_Held) * 100` and flags a student as `At_Risk` if attendance is below `75%` or marks are below `40`.
3. **Displays Individual Reports (`generate_report`)**: Prints each student's attendance percentage, marks, and status (`OK` or `At Risk` with exact reasons).
4. **Displays Summary & Charts (`show_summary`)**: Prints average attendance, average marks, count and names of `At Risk` students, and renders:
   - A **Bar Chart** of Student Attendance Percentage with a `75%` threshold line
   - A **Scatter Plot** of Attendance vs. Marks with `75%` attendance and `40` marks threshold lines

---

## Steps to Run

### 1. Prerequisites
- Python 3.x installed on your system

### 2. Install Required Libraries
```bash
pip install pandas matplotlib
```

### 3. Prepare Input Data (`students.csv`)
Ensure `students.csv` is in the same directory as `attendance_and_performance_tracker.py` with the following headers:
```csv
Name,Classes_Held,Classes_Attended,Marks
Aman,40,36,80
Riya,40,28,65
Karan,40,30,35
```

### 4. Run the Application
```bash
python attendance_and_performance_tracker.py
```

Choose an option from the interactive menu:
- `1` — View Student Report
- `2` — View Summary and Charts
- `3` — Exit

---

## Sample Input & Output

### Sample Input (`students.csv`)
```csv
Name,Classes_Held,Classes_Attended,Marks
Aman,40,36,80
Riya,40,28,65
Karan,40,30,35
```

### Sample Console Output (Option `1` — Report)
```text
================================
 STUDENT ATTENDANCE TRACKER
================================
1. Report
2. Summary and Charts
3. Exit
================================
Enter your choice: 1

========== STUDENT REPORT ==========

Aman: 90.00% | Marks 80 | OK
Riya: 70.00% | Marks 65 | At Risk (attendance below 75%)
Karan: 75.00% | Marks 35 | At Risk (marks below 40)
```

### Sample Console Output (Option `2` — Summary)
```text
========== SUMMARY ==========

Average attendance: 78.33%
Average marks: 60.00
At Risk students: 2
Names: Riya, Karan
```

### Sample Screenshots
#### Student Report Output
![Student Report Output](Testcases/Testcase%2001.png)

#### Summary Bar & Scatter Charts
![Charts Output](Testcases/Testcase%2004.png)
