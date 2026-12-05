# Motivation for using Inheritance

# class Person:
#     def __init__(self,name):
#         self.name = name

#     def greet(self):
#         return f"Hi It \'s {self.name}"

# class Employee:
#     def __init__(self,name,job_title):
#         #code duplication
#         self.name=name
#         self.job_title=job_title

#     # code duplication 
#     def greet(self):
#         return f"Hi It\'s {self.name}"


# john = Person('John Doe')
# print(john.greet())

# emp_1 = Employee('Corey Schaefer','DEV')
# print(emp_1.greet())


class Person:
    def __init__(self,name):
        self.name = name

    def greet(self):
        return f"Hi It \'s {self.name}"


class Employee (Person):
    def __init__(self,name,job_title):
        super().__init__(name)
        self.job_title=job_title




person = Person('Omar')
print(person.name)
print(person.greet())


emp_1 = Employee('Omar','Dev')
print(emp_1.name)
print(emp_1.job_title)

print(type(person))
print(type(emp_1))

print(isinstance(person,Person)) # T
print(isinstance(emp_1,Employee)) # T
print(isinstance(emp_1,Person)) # T
print(isinstance(person,Employee)) # F

print("........")
# is subclass 
print(issubclass(Employee,Person)) #T
print(issubclass(Person,Employee)) #F