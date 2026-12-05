# represent a point wtih x-axis and y-axis 

class Point2D:
    def __init__(self,x,y):
        self.__x=x
        self.__y=y

    def __str__(self):
        return f'Point2D -> ({self.__x} ,{self.__y})'
    
    @property
    def x(self):
       return self.__x

    @property
    def y(self):
       return self.__y

    @x.setter
    def x(self,x):
       self.__x=x
    @y.setter
    def y(self,y):
       self.__y=y

origin = Point2D(0,0)
print(origin)
print(origin.x)
print(origin.y)

origin.x=2
print(origin)

print(origin.__dict__)
origin.x=0
print(origin)

# Transform to Point3D by adding a new dimensio

origin.z=0 
print(origin.__dict__)

# If we want to prevent adding new attributes to the class and optimize the memory we should use __slots__
# use __slots__ 
# see point2.py