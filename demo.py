## Functions 
# def greet():
#     """Dispaly a greeting to the User"""
#     print ('Hi')


# greet()

def greet(name):
    print (f"HI {name}")

greet('Omar')


def greet_1(greeting, name):
    print(f"{greeting} {name}")


greet_1('Hello', 'John Doe')

# Function with docstring 
def add (a,b):
    """ 
    function to add any 2 numbers ,integers or floats 
    a ist 1st argument 
    b is 2nd argument
    """
    return a+b

print(add(2,3))

# keyword argument for better readability 
def  get_net_price(price,discount):
    return price * (1-discount)

# if I change the order by mistake price = 0.01 and discount = 100

net_price= get_net_price(0.01,100)
print(f"net_price= {net_price}") #-0.99  false 

net_price=get_net_price(price=100,discount=0.01)
print(f"net_price= {net_price}") 

# recursive function 
def count(n):
    if n > 0:
        print(n)
        n = n - 1 
        count(n)


count(3)

count(-1)

# sum function with a loop and a recursive function 
def sum (n):
    sum=0
    for i in range(n+1):
        sum = sum +i 
    return sum

print(f"sum = {sum(100)}") # summation of numbers from 0 to 100 


# sum function a recursive function 

def sum_recursive (n): 
    if n >0:
        return n + sum_recursive(n-1)
    else:
        return 0

print(sum_recursive(3))
# 3 + 2 +1 
# 3 + sum_recursive(2)                      -> 3+ 3 = 6 
# sum_recursive(2) = 2 + sum_recursive(1)   ->   2+ 1 = 3 
# sum_recursive(1)= 1+ sum_recursive(0).    ->   1 + 0 = 1 
# sum_recursive(0)= 0
# 



# lambda functions
def get_full_name(first_name,last_name,formatter):
    return formatter(first_name,last_name)

full_name = get_full_name('John','Doe',
                          lambda first_name,last_name : f"{first_name} {last_name}")
print(full_name)

# get full but in reverse order Doe John 
full_name = get_full_name(  'John' , 'Doe',
                          lambda first_name,last_name : f"{last_name} {first_name}")
print (full_name) # in reverse orders 

# square fucntion as lambda 

def square(n=2):
    return lambda x : x**n

sq = square()
sq3 = sq(3) ## 3 **2  = 9 
sq9 = sq(9) ## 9**2 = 81 
sq10 = sq(10) # 10**2 = 100
print(sq3)
print(sq9)
print(sq10)

callables = [] 
for i in (1,2,3):
    callables.append(lambda a=i:a)
###
print(".....")
for f in callables:
    print(f())
# 

# doc string of the function add , print it as a documentaion 
print(add(3,10)) # 13 
# documentaion of the function add
print(add.__doc__)

