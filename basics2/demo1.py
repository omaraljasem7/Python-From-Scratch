#Numpy 
# Matplotlib
# pandas 
# Files 
#OOP
import numpy as np 
a = np.array([
    [0,1,2,3,4,5],
    [10,11,12,13,14,15],
    [20,21,22,23,24,25],
    [30,31,32,33,34,35],
    [40,41,42,43,44,45],
    [50,51,52,53,54,55]
])
print(a)
print(a.shape)
print(a.ndim)
print(type(a ))
# print the elements at row=0
print(a[0,])
#print the elements at row 1 
print(a[1,])

print("all rows ")
#print all rows 
for i in range(6):
    print(a[i,])


print("........")
#print from the row 0 only the cloumns 3 :5 , prints only at index 3 and 4 , 5 is excluded 
print(a [0,3:5])
print(a[4:,4:])

print(a[:,2])
# starting from the 2nd row by step 2 , and all columns by step 2 
print(a[2::2,::2])

a=np.array([0,30,45,60,90])
b = np.array([1.0,5.55,123,0.567,25.532])

print( f"a = {a}")
print(f"b= {b}")


print("sin(a)= ", np.sin(np.pi*a))
# sin(a)=  [ 0.00000000e+00 -1.07793678e-14  1.95819692e-15 -2.15587355e-14
#  -3.91639383e-15]

#round each value in a to the nearst integer value 

print("b rounded = " , np.round(b))

# round to the next floating point number
print("b rounded= ", np.round(b,decimals=1))

# floor of b 
print("b floor = ", np.floor(b))

# ceil of b
print("b ceil = ", np.ceil(b))


# cos , tan and degress of pi 

print("cos(pi)= ", np.cos(np.pi))
print("sin(pi)= ", np.sin(np.pi))
print("degress(pi)= ",np.degrees(np.pi))


# Array 

b= np.array([1,4,7,5])
print(b)

c= np.array([
    [1,4,7,5],
    [2,8,3,2]
])

print(c)
print(b.shape)
print(c.shape)

print(c[0,]) # print 1st row of c
print(c[1,]) #print the 2nd row of 
print(c[:,0])# print 1st col of c 
print(c[:,0])

a = np.arange(12)
print(a)
a=a.reshape(3,4)
print(a)

print("size of a= ", a.size)
print("shape of= ", a.shape)
print("dim of a = ", a.ndim)
print("a dtype.name",a.dtype)
print("a itemsize: ", a.itemsize)
d = np.array([
    [1.5,2,3],
    [4,5,6]
])

f = np.array([
    [1,2],
    [3,4]
],dtype=complex)
print(f)


# zeros , ones , arange , linspace 
e =np.zeros((4,10))
print(e)


g = np.ones((2,4),dtype=np.int64)
print(g)

i = np.arange(0,2,0.3) # create array from 0 to 2 (2 is excluded ) with 0.3 step 
print(i)

j=np.arange(24).reshape(2,3,4) # 3 dimensions , 2 blocks , 3 arrays and in each array 4 columns 
print(j)


# 
print("............")


## Array operations 

a= np.array([1,-1,7,3])
b=np.array([-9,4,0,5])
c= np.array([
                [10,6,0,2],
                [1,2,3,4]
            ])

print( f"a = {a}")
print( f"b = {b }")
print( f"c= {c}")

# a +b , a-b , a*b  elementwise operations 
# matrix multiplication with the dot methods 
print("a+b= ", a+b)
print("a-b= ",a-b )
print("a*b = ", a*b)
print("a.dot(b)= " , a.dot(b))

print( (1*-9 ) + ( -1*4 ) + (7*9 ) + (3*5 )) # -9 + -4 + 0 + 15 = 2 

print("a * 2= ", a*2)
print("sin(a)= ", np.sin(a))
print("a<3", a<3)
print(f"a= {a}")
print(" sum of a= ", np.sum(a))
print("min of a = ", np.min(a))
print("max of a = ", np.max(a))
print("mean of a = ", np.mean (a))
print("median of a = ", np.median(a))
print("comulated sum = ", np.cumsum(a))
print("a[1:2]=" , a [1:2])
print("last element of a = ", a[-1])

#sorting with different sorting algorithms 

a = np.array ([
    [3,7,2,1,8,7,19,15],
    [10,2,7,4,5,5,9,1]
])

print("a=", a)

print(np.sort(a,kind='mergesort'))
print(np.sort(a,kind='quicksort'))


a=a.flatten()
print(np.sort(a))