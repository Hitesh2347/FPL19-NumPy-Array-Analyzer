
import pandas as pd

# Read number of students
n = int(input())

records = []

# Read student details
for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    records.append({
        "Name": name,
        "Mark1": int(m1),
        "Mark2": int(m2),
        "Mark3": int(m3),
        "Attendance": float(attendance)
    })

# Create DataFrame
df = pd.DataFrame(records)

# Calculate individual averages
df["Average"] = df[["Mark1", "Mark2", "Mark3"]].mean(axis=1)

# Check passing conditions
passed = (
    (df[["Mark1", "Mark2", "Mark3"]] >= 40).all(axis=1)
    & (df["Attendance"] >= 75)
)

df["Result"] = passed.map({
    True: "Pass",
    False: "Fail"
})

# Calculate class average
class_average = df["Average"].mean()

# Find topper (first student wins in a tie)
topper = df.loc[df["Average"].idxmax(), "Name"]

# Count passing students
pass_count = int(passed.sum())

# Find failed students in input order
failed_students = df.loc[~passed, "Name"].tolist()

# Display results
print(f"Class Average: {class_average:.2f}")
print(f"Topper: {topper}")
print(f"Number of students who pass: {pass_count}")

if failed_students:
    print("Failed students:", ", ".join(failed_students))
else:
    print("Failed students: None")

# Save student report
report = df.copy()
report["Average"] = report["Average"].map(lambda x: f"{x:.2f}")
report.to_csv("student_report.csv", index=False)
