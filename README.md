---

# FPL23: Student Performance Analytics

**Assignment:** FPL23

## Description
A Python program that analyzes student marks and attendance using Pandas.

## Features
- Calculates individual student averages.
- Calculates class average.
- Identifies the topper.
- Checks pass/fail conditions.
- Counts passing students.
- Displays failed students.
- Exports results to student_report.csv.

## Run the program
python3 fpl23_student_analytics.py

## Documentation
See [FPL23_README.md](FPL23_README.md) for complete details.# FPL19: NumPy Array Analyzer

**Assignment:** FPL19  
**Marks:** 5

## Description
A Python program that reads integers and creates a NumPy array.

## Features
- Displays maximum, minimum and mean.
- Displays elements at indices 1, 3, 5, etc. using slicing.
- Adds 5 to every element using vectorized addition.
- Displays mean with exactly two decimal places.

## Requirements
- Python 3
- NumPy

## Run the program
python3 numpy_analyzer.py

## Sample 1

Input:
6
10 20 30 40 50 60

Output:
Maximum: 60
Minimum: 10
Mean: 35.00
Elements at odd indices: [20 40 60]
Array after adding 5: [15 25 35 45 55 65]

## Sample 2 — Negative numbers and zero

Input:
5
-10 0 5 -5 10

Output:
Maximum: 10
Minimum: -10
Mean: 0.00
Elements at odd indices: [ 0 -5]
Array after adding 5: [-5  5 10  0 15]

## Sample 3

Input:
7
3 8 12 15 20 25 30

Output:
Maximum: 30
Minimum: 3
Mean: 16.14
Elements at odd indices: [ 8 15 25]
Array after adding 5: [ 8 13 17 20 25 30 35]

## NumPy concepts
- np.max()
- np.min()
- np.mean()
- arr[1::2]
- arr + 5
