import pandas as pd

def generate_report(df):

    totalStudent = len(df)

    pass_students = (df["Result"]=="Pass").sum()

    fail_students = (df["Result"]=="Fail").sum()

    high_marks = df["Marks"].max()

    low_marks = df["Marks"].min()

    avg_marks = df["Marks"].mean()

    avg_attend = df["Attendance"].mean()

    df = df.round(2)

    grade_d = df["Grade"].value_counts()

    df = df.round(2)

    report = pd.DataFrame({

        "Metric":[
            "Total Students",
            "Pass Students",
            "Fail Students",
            "Highest Marks",
            "Lowest Marks",
            "Average Marks",
            "Average Attendance",
            "Grade wise Distribution"
        ],

        "Value":[
            totalStudent,
            pass_students,
            fail_students,
            high_marks,
            low_marks,
            avg_marks,
            avg_attend,
            grade_d
        ]

    })

    report.to_csv("output/report.csv", index=False)

    print("Report generated successfully!")