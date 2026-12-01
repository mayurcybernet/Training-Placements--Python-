class Circle:
    def getData(self):
        self.radius = float(input("Enter radius: "))

    def calculate(self):
        self.area = 3.14 * self.radius * self.radius

    def Perimeter(self):
         self.Periarea = 2 * 3.14 * self.radius 


    def display(self):
        print("Area of Circle =", self.area,)
        print("Perimeter of Circle =", self.Periarea)



c = Circle()
c.getData()
c.calculate()
c.Perimeter()
c.display()