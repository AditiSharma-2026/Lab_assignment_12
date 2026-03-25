import pandas as pd

# Read Excel file
df = pd.read_excel("employee.xlsx")

# a) Employees in Automotive domain
automotive_emp = df[df['Department'] == 'Automotive']
print("Employees in Automotive domain:\n", automotive_emp)

# b) Details of employee by ID
emp_id = int(input("\nEnter Employee ID: "))
emp_details = df[df['Employee ID'] == emp_id]
print("Employee Details:\n", emp_details)

# d) List of Developers
developers = df[df['Designation'] == 'Developer']
print("\nList of Developers:\n", developers)