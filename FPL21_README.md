# FPL21: Missing-Value Cleaning and Group Summary

## Description
This program uses Pandas to clean missing values in category-value records.

- Converts values into numeric data.
- Replaces missing values (NA) with the mean of their category.
- Displays the number of missing values filled.
- Displays category averages alphabetically with two decimal places.
- Saves cleaned records to cleaned_data.csv.

## Run
python3 fpl21_cleaning.py

## Sample 1: Missing Value

Input:
5
Math 80
Science NA
Math 60
Science 90
English 70

Output:
Missing values filled: 1
Category averages:
English: 70.00
Math: 70.00
Science: 90.00

## Sample 2: No Missing Values

Input:
4
Math 80
Science 90
Math 60
English 70

Output:
Missing values filled: 0
Category averages:
English: 70.00
Math: 70.00
Science: 90.00

## Sample 3: Multiple Missing Values

Input:
6
Biology NA
Math 80
Biology 60
Math NA
English 70
Biology 90

Output:
Missing values filled: 2
Category averages:
Biology: 75.00
English: 70.00
Math: 80.00

## Output File
The program generates cleaned_data.csv containing the cleaned records.

## Requirements
- Python 3
- Pandas
