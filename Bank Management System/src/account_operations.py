from db_config import connect



def create_account():
    name=input("Enter Your Name >>>")
    email=input("Enter Your Email >>>")
    balance=float(input("Enter Your Opening balance >>>"))
    db=connect()
    cur=db.cursor()
    sql="INSERT INTO Accounts (Name,Email,Balance) VALUES (%s,%s,%s)"
    values=(name,email,balance)
    cur.execute(sql,values)
    db.commit()
    print("Account Created Successfull...")
    db.close()


def view_accounts():
    db=connect()
    cur=db.cursor()
    cur.execute("SELECT * FROM Accounts")
    data=cur.fetchall()
    print("All Accounts ")
    for row in data:
        print(f"Id >> {row[0]} ,Name >> {row[1]}, Email >> {row[2]} ,Balance >> {row[3]}")
    db.close()


def deposite_money():
    acc_id=int(input("Enter You Account Id..>> "))
    amount=float(input("Enter Deposite Amount..>> "))
    db=connect()
    cur=db.cursor()
    cur.execute("UPDATE Accounts SET balance=balance+%s WHERE Id=%s",(amount,acc_id))
    db.commit()
    print("Money Deposited Succcessfully....!!")
    db.close()

def withdraw_money():
    acc_id=int(input("enter Your Id Number...>>> "))
    amount=float(input("Enter Withdraw Amount...>>>"))
    db=connect()
    cur=db.cursor()
    cur.execute("SELECT balance from Accounts WHERE Id=%s",(acc_id,))
    result=cur.fetchone()
    if result and result[0]>=amount:
        cur.execute("UPDATE Accounts SET balance=balance-%s WHERE Id=%s",(amount,acc_id))
        db.commit()
        print("withdraw Successfully...")
    else:
        print("Invalid Balance..")
    
    db.close()



def check_balance():
    acc_id=int(input("Enter Your Account Id..>> "))
    db=connect()
    cur=db.cursor()
    cur.execute("SELECT Name,Balance FROM Accounts WHERE Id=%s",(acc_id,))
    result=cur.fetchone()
    if result:
        print(f"Account Holder >> {result[0]} , Balance >>{result[1]}")
    else:
        print("Account Not found")
    db.close()

def transfar_money():
    from_id=int(input("Enter Account Number Who Transfar A Money..>>>"))
    to_id=int(input("Enter Account Number To Transfar..>>>"))
    amt=float(input("Enter Amount Do You Transfar..>>>"))
    db=connect()
    cur=db.cursor()
    cur.execute("SELECT balance from Accounts WHERE Id=%s",(from_id,))
    result=cur.fetchone()
    if result and result[0]>=amt:
        cur.execute("UPDATE Accounts SET balance=balance-%s WHERE Id=%s",(amt,from_id))
        cur.execute("UPDATE Accounts SET balance=balance+%s WHERE Id=%s",(amt,to_id))
        db.commit()
        print("Transfar Successfull...!!!")
    else:
        print("Insuffecent Balance")
    db.close()