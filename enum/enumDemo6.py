from enum import Enum,auto
class State (Enum):
    PENDING = auto()
    FULLFILLED = auto()
    REJECTED =auto()


for member in State : 
    print (member.value,member.name)




print (".............")


class State (Enum):
    @staticmethod
    def _generate_next_value_(name, start, count, last_values):
        return name.lower()

    PENDING = auto()
    FULFILLED = auto()
    REJECTED = auto()


print(State.PENDING.value)
print(State.FULFILLED.value)
print(State.REJECTED.value)