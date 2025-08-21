# Establish connection to MySQL database 
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Dipak@14102003",
    database="dipakdb"
)
cursor = con.cursor()

# Check if an employee exists in the database 
def check_employee(employee_id):
    sql = 'SELECT * FROM emp WHERE id=%s'
    cursor = con.cursor(buffered=True)
    cursor.execute(sql, (employee_id,))
    employee = cursor.fetchone()
    cursor.close()
    return employee is not None

# Add a new employee 
def add_employee():
    Id = input("Enter Employee Id: ")
    if check_employee(Id):
        print("Employee already exists. Please try again.")
        return

    Name = input("Enter Employee Name: ")
    Post = input("Enter Employee Post: ")
    Salary = input("Enter Employee Salary: ")
    Address = input("Enter Employee Address: ")
    Gender = input("Enter Gender: ")
    Age = input("Enter Age: ")

    sql = 'INSERT INTO emp (id, name, post, salary, address, gender, age) VALUES (%s, %s, %s, %s, %s, %s, %s)'
    data = (Id, Name, Post, Salary, Address, Gender, Age)

    cursor = con.cursor()
    try:
        cursor.execute(sql, data)
        con.commit()
        print("Employee Added Successfully")
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        con.rollback()
    finally:
        cursor.close()


# Remove an employee 
def remove_employee():
    Id = input("Enter Employee Id: ")
    if not check_employee(Id):
        print("Employee does not exist. Please try again.")
        return

    sql = 'DELETE FROM emp WHERE id=%s'
    cursor = con.cursor()
    try:
        cursor.execute(sql, (Id,))
        con.commit()
        print("Employee Removed Successfully")
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        con.rollback()
    finally:
        cursor.close()

# Promote an employee (increase salary) 
def promote_employee():
    Id = input("Enter Employee's Id: ")
    if not check_employee(Id):
        print("Employee does not exist. Please try again.")
        return

    try:
        Amount = eval(input("Enter increase in Salary: "))
        sql_select = 'SELECT salary FROM emp WHERE id=%s'
        cursor = con.cursor()
        cursor.execute(sql_select, (Id,))
        current_salary = cursor.fetchone()[0]
        new_salary = float(current_salary) + Amount

        sql_update = 'UPDATE emp SET salary=%s WHERE id=%s'
        cursor.execute(sql_update, (new_salary, Id))
        con.commit()
        print("Employee Promoted Successfully")
    except (ValueError, mysql.connector.Error) as e:
        print(f"Error: {e}")
        con.rollback()
    finally:
        cursor.close()

# Display all employees 
def display_employees():
    try:
        sql = 'SELECT * FROM emp'
        cursor = con.cursor()
        cursor.execute(sql)
        employees = cursor.fetchall()

        print(" _________________________________________________________________________________")
        print("|    Emp ID     |     Emp Name               |      Emp Post     | Emp salary     |")
        print("|_______________|____________________________|____________________|_______________|")

        for employee in employees:
            emp_id = str(employee[0])
            emp_salary = str(employee[3])
            print("| ", employee[0], " " * (7 - len(emp_id)), "   ", "|", " ", employee[1],
                  " " * (23 - len(employee[1])), "|", " ", employee[2],
                  " " * (15 - len(employee[2])), "|", " ", employee[3],
                  " " * (20 - len(emp_salary)), "|")
            print("|_______________|____________________________|____________________|_______________|")

    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        cursor.close()

# Search for an employee by ID 
def search():
    try:
        emp_id = input("Enter Employee ID to search: ")
        sql = 'SELECT * FROM emp WHERE id = %s'
        cursor = con.cursor()
        cursor.execute(sql, (emp_id,))
        employee = cursor.fetchone()
        if employee:
            print("\n-------Employee Detail-------\n")
            print("Employee Name   : ", employee[1])
            print("Employee Post   : ", employee[2])
            print("Employee Salary : ", employee[3])
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    finally:
        cursor.close()

# Menu-driven interface for the Employee Management System 
def menu():
    while True:
        print("\nWelcome to Employee Management Record")
        print("Press:")
        print("1 to Add Employee")
        print("2 to Remove Employee")
        print("3 to Promote Employee")
        print("4 to Search Employee")
        print("5 to Display Employees")
        print("6 to Exit")
        print("------------------------------")

        ch = input("Enter your Choice: ")
        if ch == '1':
            add_employee()
        elif ch == '2':
            remove_employee()
        elif ch == '3':
            promote_employee()
        elif ch == '4':
            search()
        elif ch == '5':
            display_employees()
        elif ch == '6':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid Choice! Please try again.")

# Run the menu
menu()
