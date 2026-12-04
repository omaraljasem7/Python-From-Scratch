# class person with getter and setter 
class Person:
    def __init__(self,name,age):
        self.name=name
        self._age=age
    def set_age (self,age):
        if age <=0 :
            raise ValueError('Error: age < 0 ')
        self._age=age

    def get_age(self):
        return self._age

    def __str__(self):
        return f'Person ({self.name},{self._age})'

p1= Person('John Doe',18)
print(p1)
# access age is still posiable , to prevent that use the property 
print(p1._age)

try:
    p1.set_age(-19)
except Exception as e:
    print(e)

