# Write a program to create a class with the name employee and create a constructor and destructor. 
# Then, create an object for that class and delete the object.

class employee:
    def __init__(self, job, time):
        self.job = job
        self.time = time
    def display(self):
        print(f"The employee works as a {self.job} for {self.time} years")

emp1 = employee("clerk", 5)
emp1.display()

del emp1

