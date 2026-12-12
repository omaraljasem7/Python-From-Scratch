from enum import Enum

class Color (Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

print(type(Color.RED))
print(Color.RED)
# name and value 
print (Color.RED.value)
print(Color.RED.name)

print(isinstance(Color.RED,Color))

if Color.RED in Color:
    print(f'{Color.RED.name }:{ Color.RED.value}  -> in Color' )
else:
    print(f'{Color.RED.name} not in Color')

# equal and not equal 

if Color.RED  == Color. BLUE:
    print('Equal')

else:
    print('Not Equal')

if Color.RED == Color.RED:
    print(' Red and Red are Equal')
else:
    print('Res and Red are not equal')


var = Color.RED
print(var)
def fun(c:Color):
    if c.name == 'RED':
        print('Color is RED')
    elif c.name == 'BLUE':
        print('Color is BLUE')
    elif  c.name =='GREEN':
        print('Color is Green')
    else:
        print('unknown Color')


fun(Color.BLUE)


# Indexing a member in the Enum
print('......Indexing.......')
print(Color.RED)
print(Color['RED'])
print(Color(1))


# print all colors in Color print the values 

for color in Color:
    print(color.value)

colorList=list(Color)
print(colorList)



rgb  = dict()
for c in Color:
    if c.name=='RED':
        rgb[Color.RED] = '#ff0000'
    elif c.name=='BLUE':
            rgb[Color.BLUE] = '#0000ff'
    elif c.name=='GREEN':
        rgb[Color.GREEN] = '#00ff00'
    else:
        print('Unknown Color')


print(rgb)
print(rgb[Color.RED])
for key in rgb.keys():
    print(key)
for value in rgb.values():
    print(value)




# Enums are immutable

# change the value of Color.Red to 100

try:
    Color['RED'] = 100
except Exception as e:
    print('Enums immutable ' , e)

try: 
    Color['YELLOW'] = 4
except Exception as e:
    print('Item assignment not allowd ', e)


