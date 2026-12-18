from shape import Shape

class Square(Shape):
    def __init__(self,length):
        self.length=length
    def area(self):
        return self.length * self.length

# s =Square (3)
# print(s.area())

# print(isinstance(s,Square))
# print(isinstance(s,Shape))
# print(isinstance(s,object))
