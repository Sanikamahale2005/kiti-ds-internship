
# Retail Sales Analyzer

## Internship Details

- Organization: KUMARINFOTECH
- Domain: Data Science
- Month: 1
- Week: 2
- Task ID: DS-M1-T12
- Project: Retail Sales Analyzer

## 1. Project Overview

Retail Sales Analyzer is a Python-based project that analyzes retail sales data for the year 2025.

The project generates sales data, identifies invalid records, calculates sales revenue, and creates useful reports.

It also uses Pandas to verify the results calculated using Python and NumPy.

## 2. Project Objectives

- Generate a retail sales dataset.
- Read and validate CSV records.
- Separate valid and invalid records.
- Calculate total sales revenue.
- Analyze sales by category and city.
- Identify top-performing products.
- Analyze monthly sales trends.
- Generate JSON and text reports.
- Verify results using Pandas.

## 3. Technologies Used

- Python
- NumPy
- Pandas
- CSV
- JSON
- Object-Oriented Programming
- Exception Handling
- JupyterLab
- Git and GitHub

## 4. Project Structure

```text
sales_analyzer/
│
├── data/
│   └── sales_2025.csv
│
├── output/
│   ├── summary.json
│   └── report.txt
│
├── generate_data.py
├── loader.py
├── report.py
├── main.py
├── pandas_check.py
└── README.md
```

## 5. Dataset Information

The dataset contains randomly generated retail sales records for 2025.

| Description | Value |
|---|---|
| Total Orders | 2000 |
| Valid Orders | 1960 |
| Invalid Orders | 40 |
| Invalid Data | 2% |
| Product Categories | 5 |
| Products | 15 |
| Cities | 8 |
| Months | 12 |
| Quantity Range | 1 to 10 |
| Random Seed | 42 |

### Dataset Columns

- order_id
- date
- product
- category
- city
- quantity
- price

The dataset is synthetic and does not contain actual customer transactions.

## 6. File Description

### generate_data.py

Generates 2000 random sales records using NumPy and saves them in a CSV file.

It intentionally adds 40 invalid records to test data validation.

### loader.py

Reads the CSV file and checks each record.

Valid records and rejected records are stored separately. Rejected records also contain the reason for rejection.

### report.py

Contains the SalesReport class.

It performs sales calculations using clean records.

### main.py

Connects the loader and SalesReport class.

It generates a JSON summary and a readable text report.

### pandas_check.py

Performs independent data cleaning and sales analysis using Pandas.

It compares the results with the SalesReport class.

## 7. SalesReport Methods

| Method | Description |
|---|---|
| total_revenue() | Calculates total sales revenue |
| revenue_by(field) | Calculates revenue by category, city or product |
| top_products(n) | Returns the top N products by revenue |
| monthly_trend() | Returns a NumPy array of 12 monthly revenues |
| best_month() | Finds the month with the highest revenue |
| average_order_value() | Calculates average revenue per order |

## 8. Data Validation

The following conditions are checked before accepting a record:

- Order ID must be a positive integer.
- Date must be valid and belong to 2025.
- Product name must not be empty.
- Category must not be empty.
- City must not be empty.
- Quantity must be between 1 and 10.
- Price must be positive and finite.

Invalid records are excluded from sales calculations.

## 9. Installation

Make sure Python is installed.

Install the required libraries:

```bash
pip install numpy pandas
```

## 10. How to Run the Project

Open a terminal inside the sales_analyzer folder.

### Step 1: Generate the dataset

```bash
python generate_data.py
```

### Step 2: Test the data loader

```bash
python loader.py
```

### Step 3: Test the SalesReport class

```bash
python report.py
```

### Step 4: Generate the final reports

```bash
python main.py
```

### Step 5: Verify results using Pandas

```bash
python pandas_check.py
```

## 11. Output Files

### summary.json

Contains structured sales analysis, including:

- Total records
- Valid and rejected records
- Total revenue
- Revenue by category
- Revenue by city
- Top products
- Monthly revenue
- Best performing month
- Average order value

### report.txt

Contains the sales analysis in a readable text format.

Both files are generated inside the output folder when main.py runs successfully.

## 12. Sample Output

### Data Generation

```text
Sales data generated successfully!
-------------------------------
Total Orders: 2000
Valid Orders: 1960
Invalid Orders: 40
```

### Pandas Verification

```text
PANDAS VERIFICATION REPORT
----------------------------------------
Pandas Valid Records: 1960
Loader Valid Records: 1960
Rejected Records: 40

Total Revenue: PASS
Revenue by Category: PASS
Revenue by City: PASS
Average Order Value: PASS
Monthly Sales Trend: PASS
----------------------------------------
Tests Passed: 5 / 5
All results verified successfully!
```

## 13. Bonus Task - Pandas Verification

The following five results were verified using Pandas:

| Test | Result |
|---|---|
| Total Revenue | PASS |
| Revenue by Category | PASS |
| Revenue by City | PASS |
| Average Order Value | PASS |
| Monthly Sales Trend | PASS |

All five verification tests passed successfully.

---

# Part A - Theory Questions

## Q1. What is the difference between "w" and "a" file modes in Python?

The "w" mode is used to write data into a file. If the file already contains data, the old data is removed.

The "a" mode is used to add new data at the end of an existing file without removing the old data.

Example:

```python
with open("demo.txt", "w") as file:
    file.write("Hello\n")

with open("demo.txt", "a") as file:
    file.write("Python")
```

Output:

```text
Hello
Python
```

Both modes create a new file if it does not exist.

## Q2. Why should we avoid using a bare except?

A bare except catches almost every type of exception, including exceptions that should not normally be handled.

It can hide programming mistakes and make debugging difficult.

It is better to catch specific exceptions.

Example:

```python
try:
    number = int("abc")

except ValueError:
    print("Invalid number")
```

This handles the expected error without hiding unrelated exceptions.

## Q3. What are the shapes of x.sum(axis=0) and x.sum(axis=1)?

```python
import numpy as np

x = np.arange(12).reshape(3, 4)

print(x)
```

Output:

```text
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
```

### axis=0

It calculates the sum of each column.

```python
print(x.sum(axis=0))
```

Output:

```text
[12 15 18 21]
```

Shape: (4,)

### axis=1

It calculates the sum of each row.

```python
print(x.sum(axis=1))
```

Output:

```text
[ 6 22 38]
```

Shape: (3,)

## Q4. What does the following Pandas statement return?

```python
df.loc[df["city"] == "Pune", "sales"].mean()
```

This statement selects all records where the city is Pune.

It then selects the sales column and calculates the average sales value.

Example:

```python
import pandas as pd

df = pd.DataFrame({
    "city": ["Pune", "Mumbai", "Pune"],
    "sales": [1000, 2000, 3000]
})

result = df.loc[
    df["city"] == "Pune", "sales"
].mean()

print(result)
```

Output:

```text
2000.0
```

## Q5. Rewrite a loop that selects odd numbers and multiplies them by 3 using list comprehension.

Normal loop:

```python
numbers = [1, 2, 3, 4, 5]

result = []

for number in numbers:
    if number % 2 != 0:
        result.append(number * 3)

print(result)
```

Using list comprehension:

```python
result = [
    number * 3
    for number in numbers
    if number % 2 != 0
]

print(result)
```

Output:

```text
[3, 9, 15]
```

List comprehension makes the code shorter and easier to read.

## Q6. Why is NumPy faster than normal Python loops?

NumPy is usually faster for large numerical calculations because many of its operations are implemented using optimized compiled code.

It supports vectorized operations, which reduce the need for Python loops.

NumPy arrays also store values of the same data type efficiently in memory.

Example:

```python
import numpy as np

numbers = np.array([1, 2, 3, 4, 5])

result = numbers * 3

print(result)
```

Output:

```text
[ 3  6  9 12 15]
```

NumPy performs this operation without writing an explicit Python loop.

---

## 14. Learning Outcomes

Through this project, I practiced:

- Python functions and classes
- NumPy array operations
- Random data generation
- CSV file handling
- JSON file handling
- Exception handling
- Data cleaning and validation
- Pandas DataFrames
- Sales data analysis
- Result verification

## 15. Conclusion

The Retail Sales Analyzer project demonstrates how Python, NumPy and Pandas can be used to process and analyze retail sales data.

The project separates invalid records, calculates useful sales metrics and generates reports.

The five Pandas verification tests passed successfully.

This project helped me understand the basic workflow of a data analysis project, from data generation to result verification.
