print("    welcome to SBI bank    ")

card=int(input("insert your card"))
if card==1:
    print("card is inserted")
elif card==0:
    print("card is not inserted")

language=(input("select your language"))
if language=="English":
    print("selected English")
elif language=="kannada":
    print("selected kannada")
else:
    print("selected hindi")

pin=int(input("insert your pin"))
if pin==7676:
    print("pin inserted successfully")
else:
    print("not valid pin")

print("select option")
print("1.check balance")
print("2.withdraw")


balance=10000
option=int(input("enter your choice"))
if option==1:
    print("your balance is",balance)
elif option==2:
     withdraw = int(input("enter your withdrawal amount"))
     balance = balance-withdraw
     print("withdraw amount successfully")
     print("remaining balance is:",balance)
else:
    print("thank you visit again")



