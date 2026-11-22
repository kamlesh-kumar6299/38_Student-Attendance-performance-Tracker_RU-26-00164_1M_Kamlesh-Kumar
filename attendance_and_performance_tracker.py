
import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# PROJECT: Student Attendance & Performance
# ==========================================


# 1. LOAD AND CLEAN CSV DATA
def load_data(filename="students.csv"):

    try:
        df = pd.read_csv(filename)

    except FileNotFoundError:
        print("Error: students.csv file not found.")
        return None

    except Exception as error:
        print("Error reading CSV file:", error)
        return None

    # Required columns
    required_columns = [
        "Name",
        "Classes_Held",
        "Classes_Attended",
        "Marks"
    ]

    # Check required columns
    for column in required_columns:

        if column not in df.columns:
            print(f"Error: Missing column '{column}'.")
            return None

    # Convert numeric columns
    numeric_columns = [
        "Classes_Held",
        "Classes_Attended",
        "Marks"
    ]

    for column in numeric_columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    valid_rows = []

    # Check every row
    for index, row in df.iterrows():

        row_number = index + 1

        name = row["Name"]
        held = row["Classes_Held"]
        attended = row["Classes_Attended"]
        marks = row["Marks"]

        # Check student name
        if pd.isna(name) or str(name).strip() == "":
            print(
                f"Row {row_number} skipped: "
                "invalid Name."
            )
            continue

        # Check Classes_Held
        if pd.isna(held):
            print(
                f"Row {row_number} skipped: "
                "invalid Classes_Held."
            )
            continue

        # Check Classes_Attended
        if pd.isna(attended):
            print(
                f"Row {row_number} skipped: "
                "invalid Classes_Attended."
            )
            continue

        # Check Marks
        if pd.isna(marks):
            print(
                f"Row {row_number} skipped: "
                f"invalid Marks '{row['Marks']}'."
            )
            continue

        # Classes held must be positive
        if held <= 0:
            print(
                f"Row {row_number} skipped: "
                "Classes_Held must be greater than 0."
            )
            continue

        # Attendance cannot be negative
        if attended < 0:
            print(
                f"Row {row_number} skipped: "
                "Classes_Attended cannot be negative."
            )
            continue

        # Attendance cannot exceed total classes
        if attended > held:
            print(
                f"Row {row_number} skipped: "
                f"attended ({attended:g}) cannot "
                f"exceed held ({held:g})."
            )
            continue

        # Marks must be between 0 and 100
        if marks < 0 or marks > 100:
            print(
                f"Row {row_number} skipped: "
                "Marks must be between 0 and 100."
            )
            continue

        # Store valid row
        valid_rows.append(index)

    # Keep only valid rows
    df = df.loc[valid_rows].copy()

    # Check whether valid data exists
    if df.empty:
        print("No valid data to analyse.")
        return df

    return df


# 2. CALCULATE ATTENDANCE AND AT RISK STATUS
def analyse_data(df):

    # Calculate attendance percentage
    df["Attendance_Percentage"] = (
        df["Classes_Attended"]
        / df["Classes_Held"]
        * 100
    )

    # Identify At Risk students
    df["At_Risk"] = (
        (df["Attendance_Percentage"] < 75)
        | (df["Marks"] < 40)
    )

    return df


# 3. DISPLAY STUDENT REPORT
def generate_report(df):

    if df is None or df.empty:
        print("No valid data to analyse.")
        return

    print("\n========== STUDENT REPORT ==========\n")

    for _, student in df.iterrows():

        name = student["Name"]
        attendance = student["Attendance_Percentage"]
        marks = student["Marks"]

        if student["At_Risk"]:

            reasons = []

            if attendance < 75:
                reasons.append(
                    "attendance below 75%"
                )

            if marks < 40:
                reasons.append(
                    "marks below 40"
                )

            reason_text = " and ".join(reasons)

            print(
                f"{name}: {attendance:.2f}% "
                f"| Marks {marks:g} "
                f"| At Risk ({reason_text})"
            )

        else:

            print(
                f"{name}: {attendance:.2f}% "
                f"| Marks {marks:g} "
                f"| OK"
            )


# 4. DISPLAY SUMMARY AND CHARTS
def show_summary(df):

    if df is None or df.empty:
        print("No valid data to analyse.")
        return

    # Calculate average attendance
    average_attendance = (
        df["Attendance_Percentage"].mean()
    )

    # Calculate average marks
    average_marks = df["Marks"].mean()

    # Filter At Risk students
    at_risk_students = df[df["At_Risk"]]

    # Get At Risk student names
    risk_names = at_risk_students["Name"].tolist()

    print("\n========== SUMMARY ==========\n")

    print(
        f"Average attendance: "
        f"{average_attendance:.2f}%"
    )

    print(
        f"Average marks: "
        f"{average_marks:.2f}"
    )

    print(
        f"At Risk students: "
        f"{len(at_risk_students)}"
    )

    if risk_names:

        print(
            "Names: "
            + ", ".join(risk_names)
        )

    else:

        print("Names: None")

    # ----------------------------------
    # BAR CHART
    # ----------------------------------

    plt.figure(figsize=(8, 5))

    plt.bar(
        df["Name"],
        df["Attendance_Percentage"]
    )

    plt.title("Student Attendance Percentage")
    plt.xlabel("Student Name")
    plt.ylabel("Attendance Percentage (%)")

    # Attendance threshold
    plt.axhline(
        y=75,
        linestyle="--",
        label="75% Attendance"
    )

    plt.legend()
    plt.tight_layout()

    # ----------------------------------
    # SCATTER CHART
    # ----------------------------------

    plt.figure(figsize=(8, 5))

    plt.scatter(
        df["Attendance_Percentage"],
        df["Marks"]
    )

    plt.title("Attendance vs Marks")
    plt.xlabel("Attendance Percentage (%)")
    plt.ylabel("Marks")

    # Attendance threshold
    plt.axvline(
        x=75,
        linestyle="--",
        label="75% Attendance"
    )

    # Marks threshold
    plt.axhline(
        y=40,
        linestyle="--",
        label="40 Marks"
    )

    plt.legend()
    plt.tight_layout()

    # Display charts
    plt.show()


# 5. MAIN MENU
def main():

    # Load CSV file
    df = load_data()

    if df is None:
        return

    if df.empty:
        return

    # Analyse student data
    df = analyse_data(df)

    # Menu loop
    while True:

        print("\n================================")
        print(" STUDENT ATTENDANCE TRACKER")
        print("================================")
        print("1. Report")
        print("2. Summary and Charts")
        print("3. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":

            generate_report(df)

        elif choice == "2":

            show_summary(df)

        elif choice == "3":

            print("Thank you for using the tracker.")
            break

        else:

            print("Invalid choice. Please try again.")


# 6. PROGRAM STARTING POINT
if __name__ == "__main__":
    main()
