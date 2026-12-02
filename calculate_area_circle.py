
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        area = 3.14 * self.radius * self.radius
        print("Area of Circle =", area)


# Main Program
radius = float(input("Enter the radius of circle: "))

c1 = Circle(radius)
c1.calculate_area()
