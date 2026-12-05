# to avoid accessing the member we can use property=property (fget,fset)
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def set_age(self ,age):
        if age <= 0 or age >= 65:
            raise ValueError('wrong value for age, try other value !!!')
        self._age = age 

    def get_age(self):
        return self._age

    age=property(fget=get_age,fset=set_age)

    # age property to aoid accessing obj._age or 

p1 = Person('test',25)
print(p1.name)

print(p1.age)

p1.age=19
print(p1.age)

try:
    p1.age=-1
except Exception as e:
    print(e)