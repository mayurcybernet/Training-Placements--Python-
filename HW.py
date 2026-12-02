
# Create a Dog class and display name and breed of 5 dogs.

class Dog:

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def showinfo(self):
        print("Dog Name:", self.name)
        print("Dog Breed:", self.breed)

# Creating 5 Dog objects
d1 = Dog("Tommy", "Labrador")
d2 = Dog("Rocky", "German Shepherd")
d3 = Dog("Bruno", "Pug")
d4 = Dog("Max", "Golden Retriever")
d5 = Dog("Sheru", "Bulldog")

# Displaying dog details
d1.showinfo()
print("-------------")

d2.showinfo()
print("-------------")

d3.showinfo()
print("-------------")

d4.showinfo()
print("-------------")

d5.showinfo()