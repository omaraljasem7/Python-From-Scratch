# we want to have a Person 
# save perosn to DB 
# save person to JSON
# later without too much change just save person to XML 

# class Person ():
#     def __init__(self,name):
#         self.name=name

#     def __repr__(self):
#         return f'Person(name= {self.name})'


# class PersonStorage():
#     def save_to_database(self,person):
#         print( f'save {person} to DB')
#     def save_to_json(self,person):
#         print( f'save {person} to JSON')


# p = Person('John Doe')
# print(p)
# ps = PersonStorage()
# ps.save_to_database(p)

# ps.save_to_json(p)

# save in XML  -> to save in xml , you should change directly the class PersonStorage


class Person ():
    def __init__(self,name):
        self.name=name

    def __repr__(self):
        return f'Person(name= {self.name})'


from abc import ABC,abstractmethod

class PersonStorage(ABC):
    @abstractmethod
    def save(self):
        pass

class PersonJSON(PersonStorage):
    def save(self,person):
        print( f'save {person} to JSON')


class PersonDB(PersonStorage):
    def save(self,person):
        print( f'save {person} to DB')


p = Person('John Doe')
print(p)

ps=PersonJSON()

ps.save(p)

ps=PersonDB()
ps.save(p)


# save to XML 
class PersonXML(PersonStorage):
    def save(self,person):
        print( f'save {person} to XML')


ps=PersonXML()
ps.save(p)
