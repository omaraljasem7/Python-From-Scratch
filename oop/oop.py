import math
class Circle:

    def __init__(self,radius):
        self._radius=radius

    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self,value):
        if value < 0:
            raise ValueError('VALUE can not be negative')
        self._radius=value

    
    def area (self):
        return   math.pi * self._radius ** 2
    
c = Circle(2.12)
print(c.radius)

print(c.area())

# set a new radius 
c.radius=1
print (c.area())
