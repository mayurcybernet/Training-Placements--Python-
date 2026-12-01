class Person:
    def _init_(self,name,age):
        self.name = name
        self.age = age


p1 = Person("Sanket",20)
p_name =p1.name
p_age = p1.age
print(f"Name is {p_name} and Age is {p_age}")