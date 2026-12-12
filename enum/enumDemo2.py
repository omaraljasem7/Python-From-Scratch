# Enum Aliases 
from enum import Enum
import enum

# multpile memebrs have same value  -> Alias 

class Color(Enum):
    RED = 1
    CRIMSON=1
    SALMON =1
    GREEN  =2 
    BLUE = 2


print(Color.RED.value)
print(Color.CRIMSON.value)
print(Color.SALMON.value)

if Color.RED is Color.CRIMSON:
    print(f'{Color.CRIMSON} EQUAL to {Color.RED}')
else:
    print('NOT EQUAL')


if Color.RED is Color.SALMON:
    print(f'{Color.SALMON} EQUAL to {Color.RED}')
else:
    print('NOT EQUAL')

print(Color.SALMON)

print(Color.CRIMSON)
print(Color.RED)

print(Color(1))


# print all Colors , Colors are Red ,Green ,Blue
for c in Color:
    print(c)

print (Color.__members__)


class ResponseStatus(Enum):
    IN_PROGRESS = 1 
    REQUESTING  = 1
    PENDING = 1

    SUCCESS = 2
    OK = 2 
    FULLFILLED = 2 

    ERROR = 3
    NOT_OK = 3 
    REJECTED = 3 

code = 'OK'

if ResponseStatus[code] is ResponseStatus.SUCCESS:
    print('Resquest is successful')


for rs in ResponseStatus : # IN_PROGRESS , SUCCES , ERROR
    print(rs)


code ='REJECTED'
if ResponseStatus[code] is ResponseStatus.NOT_OK:
    print('Request rejected')


# avoiding aliases with enum.unique
try:
    @enum.unique
    class Day(Enum):
        MONDAY = 1
        TUESDAY =2
        WEDNESDAY=3
except Exception as e:
    print('No Aliases allowed')




