# class Person ():
#     def __init__(self,name):
#         self.name=name

#     def __repr__(self):
#         return (f'Person(name = {self.name})')

#     @classmethod
#     def saveDB(self, person):
#         print(f'saving {person} to the DB')


# p= Person('John Doe')
# print(p)

# Person.saveDB(p)


# 2nd Variant

# class Person():
#     def __init__(self,name):
#         self.name=name
#     def __repr__(self):
#         return(f'Person (name= {self.name})')


# class PersonDB():
#     def save(self,person):
#         print(f'save {person} to the DB')


# p = Person('John Doe')
# print(p)

# db = PersonDB()
# db.save(p)


class Person():
    def __init__(self,name):
        self.name=name
        self.db = PersonDB()
    def __repr__(self):
        return(f'Person (name= {self.name})')

    def save(self):
        self.db.save(person=self)


class PersonDB():
    def save(self,person):
        print(f'save {person} to the DB')

p= Person('John Doe')
print(p)
p.save()