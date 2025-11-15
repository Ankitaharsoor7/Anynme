class Heroine:
    def __init__(self):
        self.name="Sai pallavi"
        self.age=27
    def dance(self):
        print("sai pallavi is a good dancer")
h1=Heroine()
print(h1.name)
print(h1.age)

h1.dance()

h1.movie="fida"
print(h1.movie)

h1.age=33
print(h1.age)

del h1.movie
print(h1.movie)






