class Student:
    amount = 0
    print("Hello")
    def __init__(self,h=165,name = None):
            Student.amount = Student.amount + 1
            self.height = h
            self.name = name
    def __str__(self):
            return f"Student({self.name})"
    def __del__(self):
        print(f"{self.name}deleted")
    def grow(self,height=25):
        self.height += height

nick = Student(170,name="Nick")
print(nick)
kate = Student(165)
mmax = Student()
print(f"Nick height={nick.height}cm.")
print(f"Kate height={kate.height}cm.")
print(f"Mmax height={mmax.height}cm.")
mmax.grow(100)
print(f"Mmax height={mmax.height}cm.")
print(Student.amount)





