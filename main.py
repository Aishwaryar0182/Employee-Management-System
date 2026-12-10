
import mysql.connector

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@Aishu123",
    database="employee_management"
)

cursor = mydb.cursor()

print("Database connected successfully!")


# Add employee
def add_employee():
    name = input("Enter employee name: ")

    try:
        salary = int(input("Enter salary: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if salary <= 0:
        print("Salary must be greater than zero!")
        return

    department = input("Enter department: ")

    sql = """
    INSERT INTO employee (name, salary, department)
    VALUES (%s, %s, %s)
    """

    values = (name, salary, department)

    cursor.execute(sql, values)
    mydb.commit()

    print("Employee added successfully!")


# View employees
def view_employees():
    cursor.execute("SELECT * FROM employee")
    result = cursor.fetchall()

    if not result:
        print("No employees found!")
        return

    for employee in result:
        print(employee)


# Delete employee
def delete_employee():
    try:
        emp_id = int(input("Enter employee ID to delete: "))
    except ValueError:
        print("Please enter a valid employee ID!")
        return

    sql = "DELETE FROM employee WHERE id = %s"

    cursor.execute(sql, (emp_id,))
    mydb.commit()

    if cursor.rowcount > 0:
        print("Employee deleted successfully!")
    else:
        print("Employee ID not found!")


# Update employee
def update_employee():
    try:
        emp_id = int(input("Enter employee ID: "))
    except ValueError:
        print("Please enter a valid employee ID!")
        return

    name = input("Enter new name: ")

    try:
        salary = int(input("Enter new salary: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if salary <= 0:
        print("Salary must be greater than zero!")
        return

    department = input("Enter new department: ")

    sql = """
    UPDATE employee
    SET name = %s, salary = %s, department = %s
    WHERE id = %s
    """

    values = (name, salary, department, emp_id)

    cursor.execute(sql, values)
    mydb.commit()

    if cursor.rowcount > 0:
        print("Employee updated successfully!")
    else:
        print("Employee ID not found!")


# Search employee
def search_employee():
    try:
        emp_id = int(input("Enter employee ID: "))
    except ValueError:
        print("Please enter a valid employee ID!")
        return

    sql = "SELECT * FROM employee WHERE id = %s"

    cursor.execute(sql, (emp_id,))
    result = cursor.fetchone()

    if result:
        print("Employee found:", result)
    else:
        print("Employee not found!")


# Main menu
try:
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Delete Employee")
        print("4. Update Employee")
        print("5. Search Employee")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            delete_employee()

        elif choice == "4":
            update_employee()

        elif choice == "5":
            search_employee()

        elif choice == "6":
            print("Thank you for using Employee Management System!")
            break

        else:
            print("Invalid choice! Please try again.")

finally:
    cursor.close()
    mydb.close()
