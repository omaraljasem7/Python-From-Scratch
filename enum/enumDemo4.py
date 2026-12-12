from enum import Enum
from functools import total_ordering

@total_ordering
class PaymentStatus(Enum):
    PENDING = 1
    COMPLTED = 2
    REFUNDED = 3 

    def __str__(self):
        return f'{self.name.lower()} -> {self.value}'

    def __eq__(self, other):
        # equality using an int value 
        if isinstance(other,int):
            return self.value == other
        elif isinstance(other,PaymentStatus):
            return self is other
        return False

    def __lt__(self, other):
         if isinstance(other,int):
            return self.value < other
         elif isinstance(other,PaymentStatus):
            return self.value < other.value
         return False 

    # define bool Function return True if Completed 
    def __bool__(self):
        return self is PaymentStatus.COMPLTED

ps = PaymentStatus.PENDING

print(ps==1)
print (PaymentStatus.COMPLTED == 1) #False , 2 != 1 

# comparsion with other payment status 

print (ps is PaymentStatus.COMPLTED) # PENDING != COMPLETED  -> False


print(ps == PaymentStatus.PENDING ) # comparision with other enum 
print( ps == 1) # comparison with an integer
try :
    print (PaymentStatus.PENDING < PaymentStatus.COMPLTED)
except Exception as e:
    print ('Ordering not possiable')

print ( PaymentStatus. REFUNDED > 10) # False 10 > 3

for memeber in PaymentStatus:
    print(memeber,bool(memeber))