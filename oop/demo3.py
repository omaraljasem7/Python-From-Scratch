# class person

class Person:
    def __init__(self,first_name,last_name,age):
        self.first_name=first_name
        self.last_name = last_name
        self.age=age

    def __str__(self):
        return f'{self.first_name},{self.last_name},{self.age}'
    def __repr__(self):
        return f'Person: ({self.first_name},{self.last_name},{self.age})'

    #equal based on age 
    def __eq__(self, other):
        if isinstance(other,Person):
            return self.age == other.age
        return False

    # hash implementation
    def __hash__(self):
        return hash(self.age)

    def __bool__(self):
        if self.age < 18 or self.age > 65 :
            return False
        return True

    # del will be called if it is set = None 
    def __del__(self):
        print('__del__ was called')

john =Person('John', 'Doe',25)
jane =Person('Jane', 'Doe',25)
print(john)
print(repr(john))

print(john == jane)

# No hash method -> Type error 
try:
    print(hash(john))
except Exception as error:
    print(error)

print(bool(john)) # every object is True  before definning the function bool

p1 = Person('test','test',12)
print(p1)
print(hash(p1))
print(bool(p1))

# __del__ will be called 3x 
# p1 , john jane will be deleted 
