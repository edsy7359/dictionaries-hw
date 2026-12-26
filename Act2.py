employees = {
    "Ali": 25000,
    "Ahmed": 30000,
    "Sara": 28000
}

# Add three employees
employees["Ayan"] = 35000
employees["Zoya"] = 32000
employees["Omar"] = 27000

# Increase the salary of one employee
employees["Ali"] = employees["Ali"] + 5000

# Display all employee details
print("Employee Details:")
for name, salary in employees.items():
    print(name, ":", salary)

# Find employee with the highest salary
highest = max(employees, key=employees.get)

print("Employee with highest salary:", highest)
print("Highest Salary:", employees[highest])