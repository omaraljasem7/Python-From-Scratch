# create an empty dictionary 
empty_dict = {}
# create a prerson with first_name , last_name , age 

print(empty_dict)

person = {
    # key value pairs 
    'first_name' : 'Omar',
    'last_name':'Doe',
    'age':22
}

print(person)

# print the person at first_name
print(person['first_name'])

print(person['age'])
try:
    print(person['ssn'])
except Exception :
    print("Error ")

# get method will not give an error 
print(person.get('ssn')) 
# get with a default value 
print(person.get('ssn','0000-000-000'))

print(person)

# add a new value to the dictionary 
person['ssn'] = '0000-0000-000'
print(person)

# change a value in the dict

person['first_name'] = 'John'
print(person)
# delete a value from the dict 

# delete the ssn key from the dictionary 
del person['ssn']

print(person)

# delete the key 'first_name'

del person ['first_name']
print(person)

# print the dictaionary as key value pair 
for key, value in person.items():
    print(f"{key} -> {value}")
# print all keys 
for key in person.keys():
    print(key)

# print all the values 
for value in person.values():
    print(value)

# Dictanary comperhension

stocks = {
    'AAPL' : 121,
    'AMZN' : 3380,
    'MSFT': 219,
    'LVGO' :144
}

new_stocks= { x:y  for (x,y) in stocks.items() if y > 200 }
print(new_stocks)
