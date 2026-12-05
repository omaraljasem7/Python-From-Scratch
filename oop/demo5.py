# # class person with age handling 
# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.setAge(age)

#     def setAge(self,age):
#         if age < 18 or age > 65:
#             raise ValueError('age < 18 or age > 65 ')
#         self._age=age

#     def getAge(self):
#         return self._age



# p1=Person('omar',24)
# print(p1.name)
# print(p1.getAge())


# same class wtih prooperty 

class person :
    def __init__(self,name,age):
        self.name=name
        self.set_age(age)
    
    def set_age(self,age):
        if age < 18 or age > 65 :
            raise ValueError('age < 18 or age > 65 ')
        self._age=age

    def get_age (self):
        return self._age


p1 = person('John',19)

print(p1.name)
print(p1.get_age())

p1.set_age(22)
print(p1.get_age())

try:
    p1.set_age(-1)
except Exception as error:
    print(error)
print(p1._age) # we want to avoid this 

p1._age=55 # we want to avoid this 
print(p1.get_age()) 


# to avoid accessing the member we can use property=property (fget,fset)
