class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    # Private property    
    def get_age(self):
        return self.__age
    # set private value
    def set_age(self,age):
        if age > 0:
            self.__age = age
        else:
            print("Age must be positive")
p1= Person("Ram",90)
print(p1.name)
print(p1.get_age())
p1.set_age(24)
print(p1.get_age())
class Person:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary # protected proprty
p1 = Person("Linus", 50000)
print(p1.name)
print(p1._salary)   # can access but shouln't
# Name mangling
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
p1 = Person("Mohit",29)
print(p1._Person__age)   # Not recommended

