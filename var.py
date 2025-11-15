balance=25000
while choice>=0:
    password=int(input("enter your password"))
    if password==7676:
        print("press 1 for balance enquiry")
        print("press 2 for withdrawal")
        butt=int(input("press the key button"))
        if butt==1:
            print(balance)
        elif butt==2:
             withdrawal=int(input("enter the withdrawal amount"))
             balance=balance-withdrawal
             print(balance)