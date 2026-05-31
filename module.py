class Person:
    def __init__(self):
        print(self,"Person class created")
        self.name="bob"
        self.age=10

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

bob=Person()

print(bob.getName())
print(bob.getAge())
