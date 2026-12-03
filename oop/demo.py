# classes and objects 
class Person: 
    pass 


person = Person()

print(id(person))

print(hex(id(person)))
print(isinstance(person,Person))

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age


person = Person('John',25)
print(person.name , person.age)



# circle class 

class Circle:
    pi = 3.1415
    # private class attribut
    circle_list=[]

    def __init__(self, radius):
        self.radius=radius
        self.circle_list.append(self)


    def area(self):
        return self.radius * Circle.pi

    def getRadius (self):
        return self.radius
    def getLengthCircleList(self):
        return len(self.circle_list)
    def __str__(self):
        return f"Cricle: radius={self.radius}"


circle= Circle(3)
print(circle)
print(circle.getRadius())
print(circle.getLengthCircleList())
circle2= Circle(4)
print(circle.getLengthCircleList())


# class with default values 
class Product:
    def __init__ (self,price,discount=0):
        self.price =price
        self.discount=discount

    def set_discount (self , discount):
        self.discount = discount

    def net_price (self):
        return self.price * (1- self.discount)

product = Product(100)
print(product.net_price())
product2 = Product(100,0.1)
print(product2.net_price())

product2.set_discount(0)
print(product2.net_price())

# private attributes 
# class counter , init , increment , decrement, reset ,value 

class Counter :
    def __init__(self,counter):
        self.counter=0
    
    def value(self):
        return self.counter

    def reset(self):
        self.counter=0

    def increment(self):
        self.counter += 1 
    def decrement(self):
        self.counter -= 1

    def __str__(self):
        return f"counter:{self.counter} "

# initialise 

c = Counter(3)
print(c.counter)
#increment
c.increment()
print(c.value())
# increment 
c.increment()
print(c.value())
# 

c.decrement()
print(c.value())
#decrement 
# decrement
c.decrement()
c.decrement()
print(c.value())
# set counter = -99 
c.counter=-99
print(c.value())

print(c)
# reset
c.reset()
print(c)

# we do want to make the attribute counter a private memeber -> use _ 
# __for private functionality 

# _counter for accessing the members from outside the class


class Counter:
    def __init__(self,counter):
        self._counter = counter

    def value (self):
        return self._counter

    def increment(self):
        self._counter +=1

    def decrement(self):
        self._counter -=1 
    
    def reset(self):
        self._counter=0  


print("...........")
c = Counter(3)
print(c.value())
c.increment()
print(c.value())

print(c._counter) # accessing the element from outside the class 


# __Name Magling 
# no private access 

class CounterP:
    def __init__(self,counter):
        self.__counter = counter

    def value (self):
        return self.__counter

    def increment(self):
        self.__counter +=1

    def decrement(self):
        self.__counter -=1 
    
    def reset(self):
        self.__counter=0  

print("...........")
cc = CounterP(2)
print(cc.value())
cc.increment()
print(cc.value())
# no acces to the counter  -> Exception

try: 
    print(cc.__counter)
except Exception as e :
    print("Error -> " , e)


class Temperature:
    CELISUS = 'C'
    KELVIN ='K'
    FEHERNHEIT ='F'
    
    @staticmethod
    def cel_to_kel (c):
        return c+273.15
    @staticmethod
    def kel_to_cel(k):
        return k -274.15
    @staticmethod
    def cel_to_Feh (c):
        return  c*(9./5) +32 
    @staticmethod
    def feh_to_cel(f):
        return (f-32) * (5.0/9)
    @staticmethod
    def feh_to_kelvin (f):
        return f-32 *(5.0/9)+273.15
    @staticmethod
    def kel_to_feh(k):
        return (k-273.15) *(9./5) +32
    @staticmethod
    def format(value,unit):
        symbol =''
        if unit==Temperature.FEHERNHEIT:
            symbol='F°'
        elif unit ==Temperature.KELVIN:
            symbol='K°'
        else :
            symbol ='C°'
        return f"{value}{symbol} "



temperature  = Temperature.cel_to_Feh(35)

print(Temperature.format(temperature,Temperature.FEHERNHEIT))
