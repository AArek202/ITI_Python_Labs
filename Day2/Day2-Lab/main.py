#! /usr/bin/env python3

# files were separated for better design and security

from employee import Employee, Manager

while True:

    print("\n===== Company Employees' Data Management System =====")
    print("add  -> Add employee/manager")
    print("list -> List all employees")
    print("q    -> Exit")

    choice = input("Enter command: ").lower()

    if choice == "add":

        # add will ask for the role of the added employee first to ask for the managed department

        role = input(
            "Press 'e' for employee or 'm' for manager: "
        ).lower()

        first_name = input("First Name: ")
        last_name = input("Last Name: ")
        age = int(input("Age: "))
        department = input("Department: ")
        salary = float(input("Salary: "))

        if role == "e":

            emp = Employee(
                first_name,
                last_name,
                age,
                department,
                salary
            )

            print("Employee added successfully.")

        elif role == "m":

            managed_department = input(
                "Managed Department: "
            )

            manager = Manager(
                first_name,
                last_name,
                age,
                department,
                salary,
                managed_department
            )

            print("Manager added successfully.")

        else:
            print("Invalid option.")

    # list will show employees' salaries but not managers'
    elif choice == "list":
        Employee.list_employees()

    elif choice == "q":
        print("Program terminated.")
        break

    else:
        print("Invalid command.")
