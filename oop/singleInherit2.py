# class Employee:
#     def __init__(self,name,base_pay):
#         self.name=name
#         self.base_pay=base_pay

#     def get_pay(self):
#         return self.base_pay



# class SalesEmployee(Employee):
#     def __init__(self, name, base_pay,sales_incentive):
#          super().__init__(name,base_pay)
#          self.__sales_incentive=sales_incentive

#     def get_pay(self):
#         return self.base_pay + self.__sales_incentive

#     def __str__(self):
#         return f"SalesEmployee ,pay: {self.base_pay+self.__sales_incentive}"

# emp = Employee('omar',5000)
# print(emp.name)
# print(emp.base_pay)
# print(emp.get_pay())


# salesEmp = SalesEmployee('Omar',5000,1000)
# print(salesEmp)

class Employee :
    def __init__(self,name,base_pay,bonus):
        self.name=name
        self.base_pay=base_pay
        self.bonus=bonus

    def get_pay(self):
        return self.base_pay + self.bonus 

class SalesEmployee(Employee):
    def __init__(self, name, base_pay, bonus,sales_incentive):
        super().__init__(name, base_pay, bonus)
        self.sales_incentive=sales_incentive

    #override 
    def get_pay(self):
        return super().get_pay() + self.sales_incentive
    


emp1=Employee('omar',5000,1000)
print(emp1.name)
print(emp1.base_pay)
print(emp1.bonus)
print(emp1.get_pay())
salEmp= SalesEmployee('omar',5000,1000,2000)
print(salEmp.name)
print(salEmp.base_pay)
print(salEmp.bonus)
print(salEmp.get_pay())