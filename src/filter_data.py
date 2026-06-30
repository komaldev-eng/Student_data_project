import pandas as pd

def filter_data(df):

    print("\nFilter Options")
    print("1. Toppers")
    print("2. Failed Students")
    print("3. Low Attendance")
    print("4. Highest Study Hours")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        toppers = df[df["Marks"] >= 90]
        print(toppers)
        toppers.to_csv("output/toppers.csv", index=False)

    elif choice == 2:
        failed = df[df["Result"] == "Fail"]
        print(failed)
        failed.to_csv("output/failed.csv", index=False)

    elif choice == 3:
        low_attendance = df[df["Attendance"] < 90]
        print(low_attendance)
        low_attendance.to_csv("output/lowAttendance.csv", index=False)

    elif choice == 4:
        highest_study = df[df["StudyHours"] > 8]
        print(highest_study)
        highest_study.to_csv("output/higheststudy.csv", index=False)

    else:
        print("Invalid choice!")