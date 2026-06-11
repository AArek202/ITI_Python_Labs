#! /usr/bin/env python3


from db import conn, cursor


class Employee:
    employees = []

    # constructor
    def __init__(self, first_name, last_name, age, department, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.department = department
        self.salary = salary

        # add employee to the array of employees
        Employee.employees.append(self)

        # add employee to DB
        cursor.execute(
            """
            INSERT INTO employee
            (first_name, last_name, age, department, salary, role)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
                self.first_name,
                self.last_name,
                self.age,
                self.department,
                self.salary,
                "Employee"
            )
        )

        conn.commit()
        self.id = cursor.lastrowid

    # trasnfer function
    def transfer(self, new_department):

        # change the department attribute
        self.department = new_department

        # modify DB record
        cursor.execute(
            """
            UPDATE employee
            SET department=%s
            WHERE id=%s
            """,
            (new_department, self.id)
        )

        conn.commit()

    # fire function
    def fire(self):

        # check if employee exist, remove him fom array
        if self in Employee.employees:
            Employee.employees.remove(self)

        # remove from DB
        cursor.execute(
            "DELETE FROM employee WHERE id=%s",
            (self.id,)
        )

        conn.commit()

    # show function - only shows the data of a certain employee
    def show(self):
        print("\nEmployee Information")
        print("---------------------")
        print("ID:", self.id)
        print("First Name:", self.first_name)
        print("Last Name:", self.last_name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Salary:", self.salary)

    # List All Employees - Since we are accessing DB directly and do not need an instance to get the Data, hence the static method approach
    # List function uses show function to no repeat logic
    @staticmethod
    def list_employees():
        cursor.execute("SELECT * FROM employee")
        rows = cursor.fetchall()

        if not rows:
            print("No employees found.")
            return

        for row in rows:
            role = row[6]

            if role == "Manager":
                emp = Manager(
                    row[1], row[2], row[3],
                    row[4], row[5], row[7]
                )
                emp.id = row[0]  # keep DB id

            else:
                emp = Employee(
                    row[1], row[2], row[3],
                    row[4], row[5]
                )
                emp.id = row[0]

            emp.show()
            print("-" * 40)


class Manager(Employee):

    def __init__(
        self,
        first_name,
        last_name,
        age,
        department,
        salary,
        managed_department
    ):
        super().__init__(
            first_name,
            last_name,
            age,
            department,
            salary
        )

        self.managed_department = managed_department

        cursor.execute(
            """
            UPDATE employee
            SET role=%s,
                managed_department=%s
            WHERE id=%s
            """,
            (
                "Manager",
                self.managed_department,
                self.id
            )
        )

        conn.commit()

    # Shows Manager Data but salary is Confidential
    def show(self):
        print("\nManager Information")
        print("---------------------")
        print("ID:", self.id)
        print("First Name:", self.first_name)
        print("Last Name:", self.last_name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Salary: Confidential")
        print("Managed Department:", self.managed_department)
