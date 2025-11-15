import time
password=7676
balance=7000
print("welcome to penta bank")
print("insert your card")
print("press 1.yes 2.no")
card=int(input())
if card==1:
    print("select the language")
    print("1.english 2.kannada 3.hindi")
    lang=input()
    if lang==1:
        print("enter your pin")
        pin=int(input())
        if pin=password:
            print("select the options")
            print("press 1.balance enquiry 2.withdrawal")
            choice=int(input())
            if choice==1:
                print("your available balance",balance)
            elif choice==2:
                print("enter your amount")
                amount=int(input())
                if amt%100==0: and amt<balance:
                print("your transaction is processing")
                time.sleep(1)
                print("please collect your cash")
                time.sleep(2)
                print("do you want check your balance")
                print("press 1.yes 2.no")
                choice1=int(input())
                if choice1==1:
                    print("your available balance", is balance-amt)

                    