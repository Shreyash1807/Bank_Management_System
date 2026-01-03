from account_operations import *


def menu():
    while True:
        print("\n Bank Management System")
        print("1>>> Create Account")
        print("2>>> View Account")
        print("3>>> Deposite Money")
        print("4>>> Withdraw Money")
        print("5>>> Treansfar Money")
        print("6>>> Check Balance")
        print("7>>> Exit")

        choice=input("enter Your Choice>>> ")

        if choice=="1":
            create_account()
        elif choice=="2":
            view_accounts()
        elif choice=="3":
            deposite_money()
        elif choice=="4":
            withdraw_money()
        elif choice=="5":
            transfar_money()
        elif choice=="6":
            check_balance()
        elif choice=="7":
            print("Exiting System....!! Thanku...!!")
            break
        else:
            print("Invaide Choice...Plz Try Again!!!")