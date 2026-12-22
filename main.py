
import pandas as pd

# Create employee dataset
data = {
    "Employee_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Arun", "Priya", "Kavin", "Divya",
             "Rahul", "Meena", "Santhosh", "Nila"],
    "Department": ["IT", "HR", "Finance", "IT",
                   "Sales", "HR", "Finance", "IT"],
    "Salary": [45000, 32000, 50000, 60000,
               38000, 35000, 55000, 48000]
}

# Save employee data to CSV
df = pd.DataFrame(data)
df.to_csv("employees.csv", index=False)

# Load CSV using Pandas
df = pd.read_csv("employees.csv")

print("EMPLOYEE DATA ANALYSIS PROJECT")

# Display all employees
print("\n1. Employee Records:")
print(df.to_string(index=False))

# Calculate average salary
print("\n2. Average Salary:")
print("Rs.", round(df["Salary"].mean(), 2))

# Count employees in each department
print("\n3. Department-wise Employee Count:")
print(df["Department"].value_counts())

# Filter employees above a salary threshold
try:
    threshold = float(input("\nEnter salary threshold: "))

    filtered = df[df["Salary"] > threshold]

    print("\n4. Employees Above Threshold:")
    if filtered.empty:
        print("No employees found.")
    else:
        print(filtered.to_string(index=False))

    # Export filtered employees
    filtered.to_csv("high_salary_employees.csv", index=False)
    print("\nFiltered data exported successfully.")

except ValueError:
    print("Please enter a valid number.")

# Export department counts
df["Department"].value_counts().to_csv(
    "department_counts.csv",
    header=["Employee_Count"]
)

print("\nDepartment counts exported successfully.")
print("Project completed!")
