# class Person:

#     def __init__(self,firstname,lastname,age):
#         self.firstname=firstname
#         self.lastname=lastname
#         self.age=age

#     def getAge(self):
#         return self.age

#     def getFirstName(self):
#         return self.firstname
#     def getLastName(self):
#         return self.lastname

#     def __str__(self):
#         return f"person -> {self.firstname} , {self.lastname} , {self.age}"


# john = Person('John', 'Doe',25)
# jane =Person ('Jane', 'Doe',23)
# andrej = Person ('andrej', 'Kap',25)

# print(john)
# print(jane)
# print(andrej)

# print(id(john))
# print(hex(id(john)))

# print(john.firstname , john.lastname , john.age)

# print(john.getAge())
# print(john.getFirstName())
# print(john.getLastName())

# print()


# same class Person with getter and setter 

class Person :

    def __init__(self,firstname,lastname,age):
        self.__firstname = firstname
        self.__lastname =lastname
        self.__age=age
        self.__email= self.email

    @property
    def firstname(self):
        return self.__firstname

    @property
    def lastname(self):
        return self.__lastname
    @property
    def age(self):
        return self.__age

    @property
    def email(self):
        return self.__firstname+''+self.__lastname + '@email.com'

    @firstname.setter
    def firstname(self,firstname):
        self.__firstname=firstname

    @lastname.setter
    def lastname(self,lastname):
        self.__lastname=lastname
    @age.setter 
    def age(self,age):
        if age <=0 or age >=100:
            raise ValueError('age can not be 0 or > =100')
        self.__age=age

    # deleter for all properties 
    @firstname.deleter
    def firstname(self):
        del self.__firstname
    @lastname.deleter
    def lastname(self):
        del self.__lastname
    @age.deleter
    def age (self):
        del self.__age

    @email.deleter
    def email(self):
        del self.__email
    

    
    def __str__(self):
        return f'person:({self.__firstname},{self.__lastname},{self.age})'

person = Person('Omar','Aljasem',25)
print(person.firstname)
print(person.lastname)
print(person.age)
print(person.email)

person.firstname='John'
print(person.firstname)
print(person.email)

person.lastname='Doe'
print(person.email)

person.age=22
print(person.age)
print(person)

person.age=21

print(person)

try:
    person.age=0
except Exception as e :
    print('ERROR: ', e)
print(person)

print(person.__dict__)
del person.firstname

print(person.__dict__)

del person.lastname
del person.email
# only age left 
print(person.__dict__)