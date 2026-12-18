from math import pi
class Circle():
    def __init__(self,radius):
        self.__radius=radius

    @property
    def readius(self):
        return self.__radius

    def area(self):
        return self.__radius * self.__radius * pi


