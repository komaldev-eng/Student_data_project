# 📊 Student Data Analysis Project

## Project Overview

The Student Data Analysis Project is a Python-based application that analyzes student performance using the **Pandas** and **Matplotlib** libraries. It performs data loading, cleaning, transformation, filtering, statistical analysis, report generation, and data visualization through a menu-driven interface.

---

## Features

* Load student dataset
* Inspect dataset
* Clean and transform data
* Handle missing values
* Remove duplicate records
* Validate attendance, marks, and study hours
* Create new columns:

  * Result
  * Grade
  * Performance Score
* Filter students based on different conditions
* Perform statistical analysis
* Generate a summary report (`report.csv`)
* Visualize data using charts
* Menu-driven program

---

## Technologies Used

* Python 3
* Pandas
* Matplotlib

---

## Project Structure

```
Student_data_project/
│
├── data/
│   └── student_dataset_v2.csv
│
├── output/
│   ├── cleaned_data.csv
│   ├── report.csv
│   ├── toppers.csv
│   ├── failed.csv
│   ├── lowAttendance.csv
│   ├── higheststudy.csv
│   ├── grade_distribution.png
│   ├── pass_fail.png
│   ├── marks_histogram.png
│   ├── study_vs_marks.png
│   └── attendance_histogram.png
│
├── src/
│   ├── load_data.py
│   ├── inspect_data.py
│   ├── transform.py
│   ├── filter_data.py
│   ├── analyze.py
│   ├── report.py
│   └── visualize.py
│
├── main.py
├── README.md
└── requirements.txt
```

---

## Modules

### 1. Load Dataset

* Reads the student dataset.
* Displays the first and last five records.
* Shows dataset shape, column names, and data types.

### 2. Inspect Dataset

* Checks duplicate records.
* Finds missing values.
* Displays descriptive statistics.
* Shows memory usage.
* Displays summary information.

### 3. Transform Dataset

* Removes duplicate records.
* Fills missing values using the mean.
* Validates attendance, marks, and study hours.
* Creates:

  * Result
  * Grade
  * Performance Score
* Saves the cleaned dataset.

### 4. Filter Dataset

Creates separate CSV files for:

* Toppers (Marks ≥ 90)
* Failed Students
* Low Attendance Students
* High Study Hours Students

### 5. Analyze Dataset

Performs:

* Mean
* Maximum
* Minimum
* Pass Percentage
* Fail Percentage
* Grade Distribution
* Sorting
* GroupBy Analysis
* Correlation Matrix
* Standard Deviation
* Variance
* Median
* Mode

### 6. Generate Report

Creates `report.csv` containing:

* Total Students
* Pass Students
* Fail Students
* Highest Marks
* Lowest Marks
* Average Marks
* Average Attendance
* Grade Distribution

### 7. Visualize Data

Generates:

* Grade Distribution (Bar Chart)
* Pass vs Fail (Pie Chart)
* Marks Distribution (Histogram)
* Study Hours vs Marks (Scatter Plot)
* Attendance Distribution (Histogram)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/komaldev-eng/Student_data_project.git
```

Move into the project directory:

```bash
cd Student_data_project
```

Install the required libraries:

```bash
pip install pandas matplotlib
```

---

## Running the Project

Run the project using:

```bash
python3 main.py
```

Follow the on-screen menu to perform different operations.

---

## Output

The project generates:

* Cleaned dataset
* Filtered CSV files
* Report (`report.csv`)
* Statistical analysis
* Data visualizations
* PNG chart images


## Author

**Komal Agarwal**
