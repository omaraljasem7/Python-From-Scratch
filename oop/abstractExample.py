# Example for abstract classes in python

from abc import ABC, abstractmethod

class Employee (ABC):
    def __init__(self ,firstname,lastname):
        self.firstname=firstname
        self.lastname=lastname

    @abstractmethod
    def getSalary(self):
        pass

    @property

    def fullname(self):
        return f"{self.firstname} {self.lastname}"
        


class FullTimeEmployee(Employee):

    def __init__(self, firstname, lastname,salary):
        super().__init__(firstname, lastname)
        self.salary=salary

    def getSalary(self):
        return self.salary
    
class HourlyEmployee(Employee):
    def __init__(self, firstname, lastname,hour_pay,rate):
        super().__init__(firstname, lastname)
        self.hour_pay=hour_pay
        self.rate=rate
    def getSalary(self):
        return self.rate * self.hour_pay



class Payroll:
    def __init__(self):
        self.employee_list=[]

    def add (self,employee):
        self.employee_list.append(employee)
    def print(self):
        for emp in self.employee_list:
            print(f"{emp.fullname} -> {emp.getSalary()}$")

# emp =Employee()
# print(emp)

emp1 = FullTimeEmployee('John','Doe',5000)
print(emp1.firstname, emp1.lastname,emp1.salary)
print(emp1.getSalary())
print(emp1.fullname)

print(".............")
emp2= HourlyEmployee('Corey','Schaefer',14.00,100)
print(emp2.firstname,emp2.lastname,emp2.hour_pay,emp2.rate)
print(emp2.getSalary())
print(emp2.fullname)

print(".............")
payroll = Payroll()
payroll.add(emp1)
payroll.add(emp2)
payroll.print()


