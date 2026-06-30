def inspect_data(df):

    print("========== DATA INSPECTION ==========\n")

    print("First 5 Rows")
    print(df.head())

    print("\nLast 5 Rows")
    print(df.tail())

    print("\nShape (Rows, Columns)")
    print(df.shape)

    print("\nColumn Names")
    print(df.columns)

    print("\nData Types")
    print(df.dtypes)

    print("\nDuplicate Records")
    print(df.duplicated().sum())

    print("\nMissing Values")
    print(df.isnull().sum())

    print("\nDescriptive Statistics")
    print(df.describe())

    print("\nMemory Usage")
    print(df.memory_usage())

    print("\nSummary Information")
    df.info()