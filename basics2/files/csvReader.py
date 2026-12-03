import csv

with open ('country.csv',mode='r') as f:
    csv_reader=csv.reader(f)
    for line in csv_reader:
        print(line)

# Header 
print("...................")
with open ('country.csv',mode='r') as f:
    csv_reader=csv.reader(f)
    # overcome the Header 
    next(csv_reader)
    for line in csv_reader:
        print(line)

# indexing the line 
#['Afghanistan', '652090.00', 'AF', 'AFG'] 
# line [0] ->  'Afghanistan' 
# line [1] ->  '652090.00' 
# line [2] ->  'AF' 
# line [3] -> 'AFG' 
print("...................")
with open ('country.csv') as f: 
    csv_reader = csv.reader(f)
    for  line_no , line in enumerate(csv_reader):
        if line_no == 0 :
            print( 'Header', line)
        else :
            print('Data: ', line )


print("...................")

# example just to see the indexing of each line 
with open ('country.csv') as f: 
    csv_reader = csv.reader(f)
    for  line_no , line in enumerate(csv_reader):
        if line_no == 1 :
            print(f"country: {line[0]}, area= {line[1]}, code2= {line[2]}, code3= {line[3]} ")

# sum of the areas from the cournty.csv 

print("...................")
# Itearate over the line and just calculate the sum of the areas 

with open ('country.csv') as f:
    csv_reader=csv.reader(f)
    # overcome the Header 
    next(csv_reader)
    total_area=0
    for line in csv_reader:
        total_area += float (line[1])
    print(f"total_area = {total_area}")


print(652090.00 + 28748.00 + 2381741.00)