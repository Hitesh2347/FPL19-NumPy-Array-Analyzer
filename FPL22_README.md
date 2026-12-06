# FPL22: Sales Visualization with Matplotlib and Seaborn

## Description
This program reads labelled sales values into a Pandas DataFrame.

Features:
- Creates a Matplotlib line chart.
- Creates a Seaborn bar chart.
- Saves charts as sales_line.png and sales_bar.png.
- Displays total sales.
- Displays the label with the highest sales.
- Selects the first record when highest sales are tied.
- Displays sales values with two decimal places.

## Requirements
- Python 3
- Pandas
- Matplotlib
- Seaborn

## Run
python3 fpl22_sales.py

## Sample 1

Input:
4
January 1200
February 1500
March 1800
April 1400

Output:
Total Sales: 5900.00
Highest Sales: March (1800.00)

## Sample 2: Tied Highest Sales

Input:
4
Apple 500
Banana 800
Mango 800
Orange 400

Output:
Total Sales: 2500.00
Highest Sales: Banana (800.00)

## Sample 3: Decimal Sales

Input:
3
North 250.50
South 400.75
West 150.25

Output:
Total Sales: 801.50
Highest Sales: South (400.75)

## Generated Charts
The submitted charts sales_line.png and sales_bar.png were generated using Sample 1.

