class Laptop:
    def __init__(self):
        self.brand="HP"
        self.cost=55000

    def start(self):
         print("press the start button to start")
         print(self.cost)
         print(self)
l1=Laptop()
print(l1.brand)
print(l1.cost)
l1.start()
print(l1)