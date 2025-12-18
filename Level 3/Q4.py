class Shape:
    def area(self):print(0)
class Square(Shape):
    def __init__(s,l):s.l=l
    def area(s):print(s.l*s.l)
Square(4).area()