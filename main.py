import mysql.connector

# --- 1. THE BRIDGE (DATABASE CONNECTION) ---
try:
    mydb = mysql.connector.connect(
      host="localhost",
      user="root",
      password="admin", 
      database="payroll_system"
    )
    mycursor = mydb.cursor()
except mysql.connector.Error as err:
    print(f"Error connecting to database: {err}")
    exit()

# --- 2. THE FEATURES ---

def add_employee():
    print("\n--- Add New Employee ---")
    try:
        emp_id = int(input("Enter Employee ID (e.g., 101): "))
        name = input("Enter Employee Name: ")
        dept = input("Enter Department: ")
        salary = float(input("Enter Basic Salary: "))

        sql = "INSERT INTO employees (emp_id, name, department, basic_salary) VALUES (%s, %s, %s, %s)"
        val = (emp_id, name, dept, salary)
        
        mycursor.execute(sql, val)
        mydb.commit()
        print(f"✅ Success! Employee '{name}' added.")
    except ValueError:
        print("❌ Error: Please enter valid numbers for ID and Salary.")
    except mysql.connector.Error as err:
        print(f"❌ Database Error: {err}")

def view_payroll():
    print("\n--- Employee Payroll Details ---")
    try:
        mycursor.execute("SELECT * FROM employees")
        records = mycursor.fetchall()

        if not records:
            print("No employees found in the database.")
            return

        print(f"{'ID':<5} | {'Name':<15} | {'Dept':<10} | {'Basic':<10} | {'Net Pay':<10}")
        print("-" * 65)
        
        for row in records:
            emp_id = row[0]
            name = row[1]
            dept = row[2]
            basic = float(row[3])
            
            # Payroll Calculation: Adding allowances, subtracting deductions
            hra = basic * 0.20  # House Rent Allowance (20%)
            da = basic * 0.50   # Dearness Allowance (50%)
            pf = basic * 0.12   # Provident Fund Deduction (12%)
            net_pay = basic + hra + da - pf
            
            print(f"{emp_id:<5} | {name:<15} | {dept:<10} | ₹{basic:<9.2f} | ₹{net_pay:<9.2f}")
    except mysql.connector.Error as err:
        print(f"❌ Database Error: {err}")

def update_salary():
    print("\n--- Update Employee Salary ---")
    try:
        emp_id = int(input("Enter the Employee ID to update: "))
        new_salary = float(input("Enter the new Basic Salary: "))
        
        sql = "UPDATE employees SET basic_salary = %s WHERE emp_id = %s"
        val = (new_salary, emp_id)
        
        mycursor.execute(sql, val)
        mydb.commit()
        
        if mycursor.rowcount > 0:
            print(f"✅ Success! Salary updated for Employee ID {emp_id}.")
        else:
            print("❌ Error: Employee ID not found.")
    except ValueError:
        print("❌ Error: Please enter valid numbers.")
    except mysql.connector.Error as err:
        print(f"❌ Database Error: {err}")

def delete_employee():
    print("\n--- Remove Employee ---")
    try:
        emp_id = int(input("Enter the Employee ID to remove: "))
        
        sql = "DELETE FROM employees WHERE emp_id = %s"
        val = (emp_id,) # Note the comma, it makes it a tuple!
        
        mycursor.execute(sql, val)
        mydb.commit()
        
        if mycursor.rowcount > 0:
            print(f"✅ Success! Employee ID {emp_id} has been removed.")
        else:
            print("❌ Error: Employee ID not found.")
    except ValueError:
        print("❌ Error: Please enter a valid number.")
    except mysql.connector.Error as err:
        print(f"❌ Database Error: {err}")

# --- 3. THE MAIN MENU (USER INTERFACE) ---
def main_menu():
    while True:
        print("\n" + "="*30)
        print(" PAYROLL MANAGEMENT SYSTEM")
        print("="*30)
        print("1. Add New Employee")
        print("2. View All Employees & Payroll")
        print("3. Update Employee Salary")
        print("4. Delete Employee Record")
        print("5. Exit System")
        print("="*30)
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_payroll()
        elif choice == '3':
            update_salary()
        elif choice == '4':
            delete_employee()
        elif choice == '5':
            print("Exiting Payroll System. Have a great day!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 5.")

# --- 4. START THE PROGRAM ---
if __name__ == "__main__":
    main_menu()