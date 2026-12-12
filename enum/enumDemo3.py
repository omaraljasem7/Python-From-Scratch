import enum
from enum import Enum

class Color(Enum):
    RED = 1
    CRIMSON=1
    SALMON =1
    GREEN  =2 
    BLUE = 3

    def __str__(self):
        return f'{self.name.lower()}-> {self.value}'

    def __eq__(self, other):
        if (isinstance(other,Color)):
            return self.value == other.value
        return False
        
    

if Color.RED == Color.SALMON:
    print('Red')
else:
    print('sth else')

