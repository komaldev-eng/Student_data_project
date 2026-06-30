import pandas as pd

def load_data():

    df = pd.read_csv("data/student_dataset_v2.csv")

    print("First 5 rows\n")
    print(df.head())

    print("\nLast 5 rows\n")
    print(df.tail())

    print("\nNumber of rows and columns\n")
    print(df.shape)

    print("\nColumn Names\n")
    print(df.columns)

    print("\nData Types\n")
    print(df.dtypes)

    return df