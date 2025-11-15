import time
password=7676
balance=7000
print("welcome to penta Bank")
print("insert your card")
print("press 1.yes 2.no")
card=int(input())
if card==1:
    print("select your language")
    print("press 1.English 2.kannada 3.hindi")
    lang=int(input())
    if lang==1:
        print("enter your pin")
        pin=int(input())
        if pin==password:
            print("select the options")
            print("press 1.Balance enquiry 2.withdrawal")
            choice=int(input())
            if choice==1:
                print("your available balance",balance)
            elif choice==2:
                 print("Enter the amount")
                 amount=int(input())

                if  amount%100==0 and amount<balance:
                    print("your transaction is processing")
                    time.sleep(4)
                    print("please collect your cash")
                    time.sleep(3)
                    print("do you want to check your balance")
                    print("press 1.yes 2.no")
                    choice1=int(input())
                    if choice1==1:
                       print("your available balance",balance-amt)


                    else:
                         print("thank you visit again")

                else:
                     print("invalid option")

            else:
                 print("invalid amount")

        else:
            print("wrong password")

    else:
        print("please select only english")

else:
    print("insert the card properly")
