# FPL20: Pandas Filtering and Sorting

## Description
Reads student records into a Pandas DataFrame.
Eligible students must have marks >= 60 and attendance >= 75.
Results are sorted by marks descending and names alphabetically for tied marks.

## Run
python3 fpl20_pandas.py

## Sample 1: Eligible Students
Input:
5
Aman 80 90
Ravi 55 90
Priya 90 80
Neha 60 75
Karan 70 60

Output:
Priya 90 80.0
Aman 80 90.0
Neha 60 75.0
Total Eligible Students: 3

## Sample 2: No Eligible Students
Input:
3
Aman 50 90
Ravi 80 60
Priya 55 70

Output:
No Eligible Students
Total Eligible Students: 0

## Sample 3: Tied Marks
Input:
4
Ravi 80 90
Aman 80 85
Priya 90 95
Neha 80 80

Output:
Priya 90 95.0
Aman 80 85.0
Neha 80 80.0
Ravi 80 90.0
Total Eligible Students: 4
