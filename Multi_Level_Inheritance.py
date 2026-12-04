# Create Father, Mother and Son classes using multilevel inheritance and super().

class Father:
    def _init_(self):
        self.name = "Rahul"

    def show(self):
        print("Father:", self.name)


class Mother(Father):
    def _init_(self):
        super()._init_()
        self.mname = "Priya"

    def show(self):
        super().show()
        print("Mother:", self.mname)


class Son(Mother):
    def _init_(self):
        super()._init_()
        self.sname = "Daksh"

    def show(self):
        super().show()
        print("Son:", self.sname)


s1 = Son()
s1.show()