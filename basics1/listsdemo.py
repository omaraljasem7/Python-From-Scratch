# Intro to lists in python 

# create an empty list in python
empty_list = []
todo_list = [ 'Learn Python ', 'Numpy' ,'Pandas','Matplotlib']

for item in todo_list:
    print(item)


# list of numbers 

numbers = [1,2,3,4,5]

# list of strings 

colors = ['red','green','blue']

# list of lists

coordinates = [ [ 0,0],[1,1],[2,2]]

# Indexing forward and backward 
print(numbers[0]) # get the 1st element in numbers list 
print( numbers[1]) #get the 2nd element in numbers 

# Indexing in colors list 
print(colors[-1 ]) # get the last element in colors 
print(colors[-2]) # get the 2nd last element in colors
print(colors [-3])# get the 3rd last element in colors



# append, pop, index,  remove, , del 

print(f"numbers = {numbers}")

numbers.append(10)
print(numbers)

# del 1st element 1 from the list 
del numbers[0]
print(numbers)

# insert at a specific index , the element 100
numbers.insert(2,100)
print(numbers)

print(numbers.pop())
print(numbers)

print(numbers.remove(100))
print(numbers) 
# modify the element at index 0 to 10 
numbers[0]= 10
print(numbers)
# numbers.remove(100)
#ValueError 


# Tuples in python 
# Tuples are immutable list , no modification just retrieve 
colors = ('cyan','red','blue')
for item in colors:
    print(item)
# colors[0] = 'Test'
# print(colors)

# sort a list in ascending and deascending order 

guests = ['James','Mary','John','Charlie','Bob']
guests.sort()
print(guests)

# sort in reverse order
guests.sort(reverse=True)
print(guests)

# list of Tuples 
companies = [
    ('Google',2019,134.81),
    ('Apple',2018,260.2),
    ('Facebook',2019,70.6)
]
# sorting based on the revenue in ascending order 
companies.sort(key=lambda comapnay:comapnay[2])
print(companies)

# sorting based on the revenue in reverse order

companies.sort(key= lambda c : c[2] ,reverse= True)

print(companies)


# List slicing 

colors = ['red','orange','green','blue','black','white']
#get the the first 3 elements 
print(colors[0:3 ]) # it will get the elements at 0 , 1 ,2 index  
# get the last 3 elements 
print(colors[3:])
# print the list in reverse order 
print(colors[::-1]) # -1 step 

# print every 2nd element from the list 
print(colors[::2])
# get the index of 'green'
print(colors.index('green'))
# get the last 3 elemtns from the list 
print(colors[-3:])

# get the length of the list 
print(f"length of colors list = {len(colors)}")
# delete the 1st element from the list 
del colors[0]
print(colors)

print('.............')
# unpack a list 
orange ,green ,*other = colors;
print(orange)
print(green)
print(other)
# iterate over a list without index 
for item in colors :
    print(item,end=' ')
print()
#iterate over a list with index

for index, item in enumerate(colors):
    print(f" {index} -> {item}" )



# if city in cities get the index otherwise print it does not exist 

cities = ['New York','Cairo','Mumbai','Mexico','Beijing']
city1 = 'Osaka'
city2='Berlin'

if city1 in cities :
    print(f"{city1} in cities list ")
else:
    print(f"{city1} not in list")

# list2 
if city2 in cities :
    print(f"{city2} in cities list ")
else:
    print(f"{city2} not in list")


# Iterable and Iterator 
#  range, string , list and tuples are Iterables  
# you can iterate over a list using the literator 
# next () -> will get the element from the iterator 

for i in range (3):
    print(i,end=' ')
print()
for ch in 'Hello':
    print(ch, end=' ')
print()

myList = ['Test1','Test2']
myListIter= iter(myList)
print(next(myListIter))
print(next(myListIter))
listIter= list(myList)
print("........")
for item in listIter:
    print(item)

# map , filter and reduce 

list1=[100,200,300]
iter=map(lambda x: x *2 , list1)
print(list(iter))

# reduce  100 + 200 + 300 

iter = filter(lambda x:x>200,list1)

print(list(iter))

# reduce 
from functools import reduce 
total = reduce(lambda x,y : x+y, list1)
print(total )

# list compehension 

numbers = [1,2,3,4,5]
squares= [number**2 for number in numbers ]

print(squares)

mountains = [
    ['Makalu',8485],
    ['Lhotse',1985],
    ['K2',10012]
]
# m for x in list if condition 
highest_mountains = [m for m in mountains if m[1] > 10000]
print(highest_mountains)
