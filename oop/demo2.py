# class Person :
#     def __init__ (self,name,age):
#         self.name=name
#         self.age=age

#     def __str__ (self):
#         return f'Person ({self.name} ,{self.age})'

# person = Person('John Doe',25)

# print(person)


# same class wtih __str__ and __repr__

# class Person:
#     def __init__ (self,firstname, lastname,age):
#         self.firstname=firstname
#         self.lastname=lastname
#         self.age=age

#     def __repr__(self):
#         return f'Person ("{self.firstname}", "{self.lastname}" , "{self.age}")'

#     def __str__(self):
#         return f'( {self.firstname} , {self.lastname} , {self.age})'
    
   
# person = Person('John','Doe',25)
# print(person)

# print(repr(person))


# __eq__ based on age 
# test if 2 obejcts are equal obj1 is obj2 
# test2 obj1 == obj2 


## class person with __str__ , __init__ ,__repr__, __eq__

class Person:

    def __init__(self,firstname,lastname,age):
        self.firstname=firstname
        self.lastname=lastname
        self.age=age

    def __repr__(self):
        return f'Person({self.firstname},{self.lastname},{self.age})'
    def __str__(self):
        return f'{self.firstname},{self.lastname},{self.age}'


john = Person('John','Doe',25)

jane = Person('Jane','Doe',25)
print(john)
print(jane)

print(repr(john))
print(repr(jane))


# test jone == jane 

print(john == jane )
print(john is jane)




class PersonEq:

    def __init__(self,firstname,lastname,age):
        self.firstname=firstname
        self.lastname=lastname
        self.age=age

    def __repr__(self):
        return f'Person({self.firstname},{self.lastname},{self.age})'
    def __str__(self):
        return f'{self.firstname},{self.lastname},{self.age}'

    def __eq__(self, other):
        if isinstance(other,PersonEq):
            return self.age == other.age
        
        return False

johnE = PersonEq('John','Doe',25)
janeE= PersonEq('Jane','Doe',25)
print("...............")
print(johnE is janeE)

print(johnE == janeE)

print(johnE == 25) #False no Person object


print(hash(john)) # hash value of john
print(hash(jane)) # hash value of jane


