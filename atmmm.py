import time
password=1234
balance=7000
print("welcome to penta Bank")
print("insert your card")
print("press 1.yes 2.No")
card=int(input())
if card==1:
    print("select the language")
    print("1.English 2.kannada 3.Telugu")
    lang=int(input())
    if lang==1:
        print("enter your pin")
        pin=int(input())
        if pin==password:
            print("select the options")
            print("press 1.balance enquery 2.withdewal")
            choice=int(input())
            if choice==1:
                print("your available balance is",balance)
            elif choice==2:
                print("enter the amount")
                amt=int(input())
                if amt%100==0 and amt<balance:
                    print("your transaction is proccessing")
                    time.sleep(4)
                    print("please collect your amount")
                    time.sleep(3)
                    print("do you want to check your balance")
                    print("press 1.yes 2.no")
                    choice1=int(input())
                    if choice1==1:
                        print("your available balance is",balance-amt)
                    else:
                        print("thank you visit again")
                else:
                    print("invalid amount")
            else:
                print("invalid option")
        else:
            print("wrong pin")

    else:
        print("please select only English")
else:
    print("insert the card properly")