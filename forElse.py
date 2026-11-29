people = [
    {'name':'John','age':25},
    {'name':'Jane','age':23},
    {'name':'Peter','age':30}
]
try:
    name = input('please enter a name to search for: ')
    found = False 
    for person in people:
        if person['name'] == name:
            found = True
            print(f'person found {name} !!! ')
            break;
    if not found :
        print(f'person not found with name: {name}')
    
except Exception as error:
    print(error)

# you can replace 
# if not found :
#         print(f'person not found with name: {name}')
# with else


try:
    name = input('please enter a name to search for: ')
    found = False 
    for person in people:
        if person['name'] == name:
            found = True
            print(f'person found {name} !!! ')
            break;
    else:
        print(f'person not found with name: {name}')
    
except Exception as error:
    print(error)



# guess game 
from random import randint 
MIN =0 
MAX =10
secret_number = randint(MIN,MAX)
attempt = 0 
guess_number = int (input(f"please enter a number from {MIN} to {MAX}: "))
while True:
    attempt +=1 
    if guess_number > secret_number:
        print(f' {guess_number} was greater than secret number, try again')
        guess_number = int(input('enter a number: '))
    elif guess_number < secret_number:
        print(f' {guess_number} was smaller than secret number, try again')
        guess_number = int(input('enter a number: '))
    else:
        print(f"guess: {guess_number} and  secret= {secret_number}")
        print(f"attempt = {attempt}")
        break


