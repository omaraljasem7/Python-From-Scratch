from enum import Enum
from functools import total_ordering


class OrderedEnum (Enum):
    def __lt__(self, other):
        if isinstance (other,OrderedEnum):
            return self.value < other.value
        return NotImplemented


class ApprovalStatus(OrderedEnum):
    """
    Inherting is possiable, if there is no member in the base class
    """
    PENDING = 1
    IN_PROGRESS = 2
    APPROVED=3 


status = ApprovalStatus.IN_PROGRESS

if (status < ApprovalStatus.APPROVED):
    print ('Not Approved')
else :
    print('Approved')


status = ApprovalStatus.APPROVED

if (status < ApprovalStatus.APPROVED):
    print ('Not Approved')
else :
    print('Approved')

print(help(OrderedEnum))