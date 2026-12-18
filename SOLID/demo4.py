# 4. I – Interface Segregation Principle (ISP)
# Interface should be small as possiable 


from abc import ABC,abstractmethod

# class Vehichle(ABC):
#     @abstractmethod
#     def go(self):
#         pass

#     @abstractmethod
#     def fly(self):
#         pass



# class AirCraft(Vehichle):
#     def go(self):
#         print('Go from AirCraft')
#     def fly(self):
#         print('fly from AirCraft')


# class Car(Vehichle):
#     def go(self):
#         print('Go from AirCraft')
#     # fly should not be implemeented in this class -> Wrong 
#     def fly(self):
#         print('fly from Car')


class Movable(ABC):
    @abstractmethod
    def go(self):
        pass

class Flyable(Movable):
    @abstractmethod

    def fly(self):
        pass


# AirCradft extends from Flyable 
# Car extends from Movable

class AirCraft(Flyable):
    def go(self):
        print('Go from AirCraft')
    def fly(self):
        print('Fly from AirCraft')

class Car(Movable):
     def go(self):
        print('Go from Car')



c = Car()
c.go()


ac=AirCraft()
ac.go()
ac.fly()