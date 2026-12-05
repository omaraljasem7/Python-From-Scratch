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





class Point3D(Point2D):
    __slots__ = {'__z'}  # Tipp: Üblicherweise nutzt man hier ein Tupel ('__z',)

    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.__z = z

    def __str__(self):
        return f'Point3D : ({self.x}, {self.y}, {self.__z})'
   


   

origin2D =Point2D (0,0)
print(origin2D)

origin3D=Point3D(0,0,0)
print(origin3D)

try : 
    origin2D.z  = 0 

    print(origin3D)
except Exception as e :
    print(e)


try: 
    print(origin2D.__dict__)
except Exception as e :
    print(e)