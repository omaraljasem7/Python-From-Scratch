# represent a point wtih x-axis and y-axis 

class Point2D:
    __slots__ = ('__x','__y')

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
# adding a new attribute will not work 
# accessing __dict__ will not work
try:
   origin.z=0
except Exception as e:
   print('Error while adding a new attibute z -> ',e)

#trying print __dict__

try:
   print(origin.__dict__)
except Exception as e:
   print(e)

