
# Create a Car class and display car details.
# If the year is less than 2000, print that the car should go in scrap.

class Car:

    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def showinfo(self):
        print("Car Name:", self.name)
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Year:", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap.")


# Creating objects
c1 = Car("Swift", "Maruti", "White", 1998)
c2 = Car("Thar", "Mahindra", "Black", 2022)

# Displaying car information
c1.showinfo()

print("----------------")

c2.showinfo()
