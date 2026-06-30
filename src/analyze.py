import pandas as pd

def analyze_data(df):

    # Analysis

    print("Marks mean:\n")
    print(df["Marks"].mean())

    print("Marks maximum:\n")
    print(df["Marks"].max())

    print("Marks minimum:\n")
    print(df["Marks"].min())

    print("Attendance mean:\n")
    print(df["Attendance"].mean())

    print("StudyHours mean:\n")
    print(df["StudyHours"].mean())

    print("Number of pass students\n")
    pass_students = (df["Result"] == "Pass").sum()

    percent_pass = (pass_students / len(df)) * 100

    print(percent_pass)

    print("Number of fail students\n")
    fail_students = (df["Result"] == "Fail").sum()

    fail_percent = (fail_students / len(df)) * 100
    print(fail_percent)

    print("Count the grades\n")
    print(df["Grade"].value_counts())

    # Sorting

    print("Sorting the marks columns in ascending\n")
    print(df.sort_values(by="Marks"))

    print("Sorting the attendance columns in ascending\n")
    print(df.sort_values(by="Attendance"))

    print("Sorting the Studyhours columns in ascending\n")
    print(df.sort_values(by="StudyHours"))

    print("Sorting the marks columns in descending\n")
    print(df.sort_values(by="Marks", ascending=False))

    print("Sorting the attendance columns in descending\n")
    print(df.sort_values(by="Attendance", ascending=False))

    print("Sorting the studyhours columns in descending\n")
    print(df.sort_values(by="StudyHours", ascending=False))

    # GroupBy

    print("Using groupby")
    print(df.groupby("Grade")["Marks"].mean())

    print(df.groupby("Grade")["Name"].count())

    print(df.groupby("Grade")["Attendance"].mean())

    # Statistical Analysis

    print("Mean of the data\n")
    print(df.mean(numeric_only=True))

    print("Median of the data\n")
    print(df.median(numeric_only=True))

    print("Mode of the data\n")
    print(df.mode(numeric_only=True))

    print("Standard Deviation of the data\n")
    print(df.std(numeric_only=True))

    print("Variance of the data\n")
    print(df.var(numeric_only=True))

    print("Correlation Matrix of the data\n")
    print(df.corr(numeric_only=True))

    df = df.round()