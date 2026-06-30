from src.load_data import *
from src.clean_data import *
from src.transform import *
from src.filter_data import *
from src.analyze import *
from src.report import *
from src.visualize import *

df = None

while True:

    print("\n========== STUDENT DATA ANALYSIS SYSTEM ==========")
    print("1. Load Dataset")
    print("2. Inspect Dataset")
    print("3. Transform Dataset")
    print("4. Filter Dataset")
    print("5. Analyze Dataset")
    print("6. Generate Report")
    print("7.Visualization Report")
    

    choice = int(input("Enter your choice: "))

    if choice == 1:
        df = load_data()
        print("Dataset loaded successfully.")

    elif choice == 2:
        if df is not None:
            inspect_data(df)
        else:
            print("Please load the dataset first.")

    elif choice == 3:
        if df is not None:
            df = transform_data(df)
            print("Transformation completed.")
        else:
            print("Please load the dataset first.")

    elif choice == 4:
        if df is not None:
            filter_data(df)
            print("Filtering completed.")
        else:
            print("Please load the dataset first.")

    elif choice == 5:
        if df is not None:
            analyze_data(df)
        else:
            print("Please load the dataset first.")

    elif choice == 6:
        if df is not None:
            generate_report(df)
        else:
            print("Please load the dataset first.")
    elif choice == 7:
        if df is not None:
            visualize_data(df)
        else:
            print("Please load the dataset first.")             

    else:
        print("Invalid choice! Please try again.")
