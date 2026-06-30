import pandas as pd

def transform_data(df):

    print("Remove Duplicates\n")
    df = df.drop_duplicates()

    print("Fill the missing values using mean\n")
    df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

    print("Attendance range\n")
    df = df[(df["Attendance"] >= 0) & (df["Attendance"] <= 100)]

    print("Marks range\n")
    df = df[(df["Marks"] >= 0) & (df["Marks"] <= 100)]

    print("Studyhours range\n")
    df = df[(df["StudyHours"] >= 0) & (df["StudyHours"] <= 24)]

    print(df.head())

    print(df.isnull().sum())

    print("Creating new Result column\n")

    def result(mark):
        if mark >= 40:
            return "Pass"
        else:
            return "Fail"

    df["Result"] = df["Marks"].apply(result)

    print("Creating new Grade column\n")

    def grade(mark):
        if mark >= 90:
            return "A"
        elif mark >= 80:
            return "B"
        elif mark >= 70:
            return "C"
        elif mark >= 60:
            return "D"
        else:
            return "F"

    df["Grade"] = df["Marks"].apply(grade)

    print("Creating Performance Score\n")

    # Marks = 60%
    # Attendance = 20%
    # Study Hours = 20%

    df["Performance_score"] = (
        df["Marks"] * 0.6 +
        df["Attendance"] * 0.2 +
        df["StudyHours"] * 0.2
    )

    print(df.columns)

    print("Rounding off numeric values\n")
    df = df.round(2)

    df.to_csv("output/cleaned_data.csv", index=False)

    print("Transformation Completed Successfully!")

    return df