from database import create_tables
from employee import EmployeeSystem

create_tables()
system = EmployeeSystem()
while True:
    print("""
1. Add Employee
2. View Employees
3. Search Employee
4. Update Salary
5. Delete Employee
6. Exit
""")
    choice=input("Choose: ")
    if choice=="1":
        name=input("Name: ")
        age=int(input("Age: "))
        department=input("Department: ")
        salary=float(input("Salary: "))
        position=input("Position: ")
        system.add_employee(name,age,department,salary,position)
    elif choice=="2":
        system.view_employees()
    elif choice=="3":
        name=input("Search name: ")
        system.search_employee(name)
    elif choice=="4":
        id=int(input("Employee ID: "))
        salary=float(input("New salary: "))
        system.update_salary(id,salary)
    elif choice=="5":
        id=int(input("Employee ID: "))
        system.delete_employee(id)
    elif choice=="6":
        break
