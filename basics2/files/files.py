f= open('index.txt' , mode='r')
contents = f.read()

print(contents)

f.close()


## other mthod to read 
f = open('index.txt', mode='r')
contents = f.readlines()

for item in contents:
    print(item)

f.close()



