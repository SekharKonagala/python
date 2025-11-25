
import mysql.connector as db
import random
from datetime import datetime


# CONNECT TO DB
con = db.connect(user="root", password="chanti123", host="localhost", database="bank")
cur = con.cursor()

# ACCOUNT NUMBER GENERATOR
def generate_account_id():
    return random.randint(10**14, 10**15 - 1)


# ADMIN LOGIN
def login():
    admin_id = input("Enter admin ID: ")
    password = input("Enter password: ")
    cur.execute("SELECT password FROM admin WHERE admin_id = %s", (admin_id,))
    res = cur.fetchone()
    if res:
        stored_password = res[0]
        if password == stored_password:
            print("   LOGIN SUCCESSFULLY.   ")
            return True
        else:
            print("   WRONG PASSDWORD.   ")
            return False
    else:
        print("   ADMIN ID NOT FOUND.   ")
        return False



# VIEW ALL USERS
def view_all_users():
    print("//*** All Registered Users ***//")
    cur.execute("SELECT * from user")
    users = cur.fetchall()
    print(users)
# VIEW ONE USER DETAILS
def view_one_user_by_admin():
    print("\n-- View User Details --")
    customer_id = input("Enter the user's customer_id: ")
    cur.execute("SELECT * FROM user WHERE customer_id = %s", (customer_id,))
    user = cur.fetchone()

    if user:
        print("//*** User Account Details ***//")
        print(f"Customer ID  : {user[0]}")
        print(f"Name         : {user[1]}")
        print(f"Age          : {user[2]}")
        print(f"Mobile       : {user[3]}")
        print(f"Gender       : {user[4]}")
        print(f"Email        : {user[5]}")
        print(f"Aadhaar No.  : {user[6]}")
        print(f"Account Type : {user[7]}")
        print(f"Created At   : {user[9]}")
        print(f"Account ID   : {user[10]}")
        print(f"Amount       : {user[11]}")
        print("-" * 30)
    else:
        print("No user found.")

#VIEW TRANSACTION OF ONE USER
def view_trans_of_one_user():
    user_account=input('enter the account number :')
    cur.execute('select * from transactions where account_id=%s',[user_account])
    result=cur.fetchall()
    print(result)
    return result

# VIEW TRANSACTION OF ONE DAY
def view_trans_day():
    day_date_trans=input('Enter the day_date you want:')
    cur.execute('''select *,DAY(date_time)day from transactions having day =DAY(CURDATE())''')
    data=cur.fetchall()
    print(data)
    return data

#  REGISTER USER
def register_user():
    print("//*** User Registration ***//")
    name = input("Enter full name: ")
    age = int(input("Enter age: "))
    mobile = int(input("Enter 10-digit mobile number: "))
    gender = input("Enter gender (Male/Female/Others): ")
    email = input("Enter email: ")
    cur.execute("SELECT email FROM user WHERE email = %s", (email,))
    if cur.fetchone():
        print("This email is already registered. Please log in or use a different email.")
        return 
    aadhaar = int(input("Enter 12-digit Aadhaar number: "))
    acc_type = input("Enter account type (Savings/Current): ")
    while True:
        pin = input("Set a 4-digit numeric PIN: ")
        if pin.isdigit() and len(pin) == 4: # CHECK PIN 4 DIGIT OR NOT.
            break
        print("PIN must be exactly 4 digits.")
    acc_id = generate_account_id() # ACCOUNT ID 
    values = """
        INSERT INTO user (
            username, user_age, mobileno, gender, email,
            aadhaarno, account_type, pinno, Account_id
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    data = (name, age, mobile, gender, email, aadhaar, acc_type, pin, acc_id)
    cur.execute(values, data)
    con.commit()
    print(" Registration successful!")
    print("Your Account ID is:", acc_id)


#  USER LOGIN MENU
def user_login():
    print("//*** User Login ***//")
    account_id = input("Enter your registered account_id: ")
    pin = input("Enter your 4-digit PIN: ")

    cur.execute("SELECT customer_id FROM user WHERE account_id = %s AND pinno = %s", (account_id , pin))
    user = cur.fetchone()
    if user:
        return user[0], account_id
    else:
        print(" Incorrect account ID or PIN.")
        return None,None


#VIEW ACCOUNT DETAILS
def view_account_details(user_id):
    query = "SELECT * FROM user WHERE customer_id = %s"
    cur.execute(query, (user_id,))
    user = cur.fetchone()
    if user:
        print("*** Your Account Details ***")
        print(f"Name         : {user[1]}")
        print(f"Age          : {user[2]}")
        print(f"Mobile       : {user[3]}")
        print(f"Gender       : {user[4]}")
        print(f"Email        : {user[5]}")
        print(f"Aadhaar No.  : {user[6]}")
        print(f"Account Type : {user[7]}")
        print(f"Created At   : {user[9]}")
        print(f"Account ID   : {user[10]}")
        print(f"Amount       : {user[11]}")
        print("*" * 30)
    else:
        print("Account not found.")

# CREDIT  AMOUNT
import random
from datetime import datetime
def credit_amount(account_id):
    cur.execute("SELECT avl_balance FROM user WHERE account_id = %s", (account_id,))
    res = cur.fetchone()
    if res:
        avl_balance = res[0]
        amount_input = input("Enter amount to be credited: ")
        if amount_input.isdigit():
            amount = int(amount_input)
            if amount > 0:
                transaction_id = 'tnx' + str(random.randint(100000, 999999999))
                date_time = datetime.now()
                avl_balance += amount
                cur.execute("""
                    INSERT INTO transactions (transaction_id, account_id, transaction_type, amount, date_time)
                    VALUES (%s, %s, %s, %s, %s)
                """, (transaction_id, account_id, 'Credit', amount, date_time))

                cur.execute("UPDATE user SET avl_balance = %s WHERE account_id = %s", (avl_balance, account_id))
                con.commit()

                print(f" ₹{amount} credited.\nUpdated balance: ₹{avl_balance}")
            else:
                print(" Amount must be greater than zero.")
        else:
            print(" Invalid input. Please enter digits only.")
    else:
        print(" Account not found.")


# DEBIT AMOUNT
def debit_amount(account_id):
    cur.execute("SELECT avl_balance FROM user WHERE account_id = %s", (account_id,))
    res = cur.fetchone()
    if res:
        avl_balance = res[0]
        amount_input = input("Enter amount to be debited: ")
        if amount_input.isdigit():
            amount = int(amount_input)
            if 0 < amount <= avl_balance:
                transaction_id = 'tnx' + str(random.randint(100000, 999999999))
                date_time = datetime.now()
                avl_balance -= amount
                cur.execute("""
                    INSERT INTO transactions (transaction_id, account_id, transaction_type, amount, date_time)
                    VALUES (%s, %s, %s, %s, %s)
                """, (transaction_id, account_id, 'Debit', amount, date_time))
                cur.execute("UPDATE user SET avl_balance = %s WHERE account_id = %s", (avl_balance, account_id))
                con.commit()
                print(f" ₹{amount} debited.\nUpdated balance: ₹{avl_balance}")
            else:
                print(" Insufficient balance or invalid amount.")
        else:
            print(" Invalid input. Please enter digits only.")
    else:
        print(" Account not found.")


# CHANGE PIN
def change_pin():
    account_id=input("Enter the account number :")
    cur.execute("SELECT pinno FROM user WHERE account_id = %s", (account_id,))
    res = cur.fetchone()
    if res:
        old_pin=input("Enter old PIN:") 
        new_pin = input("Enter new PIN: ")
        confirm_pin = input("Confirm new PIN: ")
        if new_pin == confirm_pin:
            cur.execute("UPDATE user SET pinno = %s WHERE account_id = %s", (new_pin, account_id))
            con.commit()
            print("PIN updated successfully.")
            return "Your PIN has been changed successfully."
        else:
            print("New PINs do not match.")
            return "PIN change failed: mismatch."
    else:
        print("Account not found.")
        return "PIN change failed: user not found."

# STATEMENT
def statement():
    account_id=input("Enter the account number :")
    cur.execute('select * from transactions where account_id=%s',[account_id])
    res=cur.fetchall()
    print(res)
    return f'{res}'

# MAIN MENU
while True:
    print("\n==== Bank Management System ====")
    print("1. Admin Login")
    print("2. User Login")
    print("3. Exit")
    choice = input("Choose an option: ")
    if choice == '1':
        if login():  
            while True:
                print("\n//*** ADMIN MENU ***//")
                print("1. View All Users")
                print("2. View Complete Account Details Of Particular User")
                print("3. View Complete Transactions Of Particular User")
                print("4. View Complete Transactions of Particular Day")
                print("5. Exit")
                ch = input("Choose one option: ")
                if ch == '1':
                    view_all_users()
                elif ch == '2':
                    view_one_user_by_admin()
                elif ch == '3':
                    view_trans_of_one_user()
                elif ch == '4':
                    view_trans_day()
                elif ch == '5':
                    print("THANK YOU")
                    break
                else:
                    print("Invalid option.")
        else:
            print("Login failed.")
    elif choice == '2':
        print("\n1. Registration")
        print("2. Login")
        ch = input("Choose one option: ")
        if ch == '1':
            print("Registration Form")
            res = register_user()
            print(res)
        elif ch == '2':
            print("Login")
            user_id,account_id = user_login()
            if user_id:
                while True:
                    print("\n//*** Account Menu ***//")
                    print("1. View Account Details")
                    print("2. Credit Amount")
                    print("3. Debit Amount")
                    print("4. Pin Change")
                    print("5. Statement")
                    print("6. Exit")
                    ch = input("Choose one option: ")
                    if ch == '1':
                        view_account_details(user_id)
                    elif ch == '2':
                        credit_amount(account_id)
                    elif ch == '3':
                        debit_amount(account_id)
                    elif ch == '4':
                        change_pin()
                    elif ch == '5':
                        statement()
                    elif ch == '6':
                        print("THANK YOU")
                        break
                    else:
                        print("Enter a correct option.")
            else:
                print("User login failed.")

    elif choice == '3':
        print("Exiting system. THANK YOU!")
        break
    else:
        print("Invalid option. Try again.")
cur.close()
con.close()

