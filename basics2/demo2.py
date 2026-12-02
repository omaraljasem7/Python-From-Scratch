# Tuples unpacking 
x,y=(1,2)
print(f"x={x}")
print(f"y={y}")

x = (3,) # this is a tuple  with one element
print(x)
print(type(x))

# swap 2 elements 
x= 1
y= 2
x,y=y,x 
print(x) # 2 
print(y) # 1 

# define a function that can accepts any number of arguments 

def add(x,y):
    return x+y

print(add(2,3))

def add(*args):
    total = 0
    for i in args:
        total += i
    return total

print(f"total ={add(1,2,3,4,5)}")


def func(x,y,*args):
    print(f"x={x}")
    print(f"y={y}")
    print(f"args={args}")

func(2,3,1,2,3,4,5)

def point (x,y):
    return f'({x},{y})'

print(point(2,3))

# keyword arguments 
# **kwargs as a dictionary 

config ={
    'server':'localhost',
    'port':3306,
    'user':'root'
}

# define a method that takes this dictionary as an arugemnt 
def connect(**kwargs):
    print(kwargs)

connect(**config)

def fn (*args,**kwargs):
    print(args) # as a tuple 
    print(kwargs) #as a dictionary

fn(1,2,x=10,y=20)

args = (2,3)

dict = {
    'x': 10,
    'y': 20
}

fn(*args,**dict)


r,g  = (192,255)
print(f"r = {r}")
print(f"g = {g}")

r,g , *other = (192,210,100,0.5) 
print(r)
print(g)
print(other) # as alist 

