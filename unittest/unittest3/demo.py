a = [1,2,3]
b = [1,2,3]

print ( a == b)
print (a is b )
c = a 

print ( a == c)
print (a is c )

# change value in a from the variable c 
c[0]=10
print(a)
a[0]=1
print(a)
print(c)

