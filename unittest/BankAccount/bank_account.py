# init , withdraw , deopsit
class BankAccount():
    def __init__(self,balance):
        # Error handling 
        if balance <= 0 : 
            raise ValueError('balance can not be < 0 !!!')
        self._balance = balance

    #get
    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self,value):
        if value <= 0 :
            raise ValueError('value can not be < 0 !!!')
        self._balance=value

    def deposit(self,amount):
        # error handling
        if amount <= 0:
            raise ValueError('amount < or = 0 not allowed !!!')

        self._balance += amount

    def withdraw(self,amount):
        # errorhandling
        if amount > self._balance:
            raise ValueError('amount  can not be > balance')
        self._balance -= amount

    def __str__(self):
        return f'BankAccount balance = {self._balance}'





# bank = BankAccount(100)
# print(bank)
# print(bank.balance)


# bank.balance=200
# print(bank)
# try:
#     bank.balance=0
#     print(bank)
# except Exception as e:
#     print(e)

# # # deposit  and withdraw

# bank.deposit(50)
# print(bank)

# # # withdraw 

# bank.withdraw(200)
# print(bank)

# # # with draw againg but try amount > balance 
# try:
#     bank.withdraw(100)
#     print(bank.balance)
# except Exception as e:
#     print(e)

# print (bank)
# try: 
#     bank.deposit(-10)
#     print(bank)

# except Exception as e:
#     print(e)


# print(bank)
