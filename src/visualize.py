import pandas as pd
import matplotlib.pyplot as plt

def visualize_data(df):

    # -----------------------------
    # 1. Grade Distribution
    # -----------------------------
    plt.figure(figsize=(6,4))
    df["Grade"].value_counts().plot(kind="bar")
    plt.title("Grade Distribution")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig("output/grade_distribution.png")
    plt.show()

    # -----------------------------
    # 2. Pass vs Fail
    # -----------------------------
    plt.figure(figsize=(6,6))
    df["Result"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )
    plt.ylabel("")
    plt.title("Pass vs Fail")
    plt.tight_layout()
    plt.savefig("output/pass_fail.png")
    plt.show()

    # -----------------------------
    # 3. Marks Distribution
    # -----------------------------
    plt.figure(figsize=(6,4))
    plt.hist(df["Marks"], bins=10)
    plt.title("Marks Distribution")
    plt.xlabel("Marks")
    plt.ylabel("Students")
    plt.tight_layout()
    plt.savefig("output/marks_histogram.png")
    plt.show()

    # -----------------------------
    # 4. Study Hours vs Marks
    # -----------------------------
    plt.figure(figsize=(6,4))
    plt.scatter(df["StudyHours"], df["Marks"])
    plt.title("Study Hours vs Marks")
    plt.xlabel("Study Hours")
    plt.ylabel("Marks")
    plt.tight_layout()
    plt.savefig("output/study_vs_marks.png")
    plt.show()

    # -----------------------------
    # 5. Attendance Distribution
    # -----------------------------
    plt.figure(figsize=(6,4))
    plt.hist(df["Attendance"], bins=10)
    plt.title("Attendance Distribution")
    plt.xlabel("Attendance")
    plt.ylabel("Students")
    plt.tight_layout()
    plt.savefig("output/attendance_histogram.png")
    plt.show()

    print("Visualizations created successfully!")