class polygon:
    def __init__(self,primeter,apothem):
        self.perimeter = primeter
        self.apothem = apothem

    def area(self):
        return 1/2 * self.apothem * self.perimeter

user = polygon(30,20)

print(user.area())