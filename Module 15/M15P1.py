# Christopher Monarrez M15P1

# Variables


# Classes

class employee:
    def __init__(self, name, salary):
        # Name
        self.name = name
        # Salary
        self.salary = salary

class manager(employee):
    def long_term_bonus(self):
        return self.salary * .40

# Calculations


# Employees Names 
employee_1 = employee("John", 45000)
employee_2 = employee("Trisha", 50000)

# Manager Names

manager_1 = manager("Jorge", 90000)
manager_2 = manager("Tre", 95000)


# Display

# Prints Employees and Managers
print("Employee 1")
print("Name: ", employee_1.name)
print("Salary: ", employee_1.salary)
print()

print("Employee 2")
print("Name: ", employee_2.name)
print("Salary: ", employee_2.salary)
print()

print("Manager 1")
print("Name: ", manager_1.name)
print("Salary: ", manager_1.salary)
print("Bonus: ", manager_1.long_term_bonus)
print()

print("Manager 2")
print("Name: ", manager_2.name)
print("Salary: ", manager_2.salary)
print("Bonus: ", manager_2.long_term_bonus)
print()
