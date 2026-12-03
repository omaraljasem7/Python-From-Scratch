import csv
import os
header = ['name','area','country_code2','country_code3']
data = ['Afghanistan',652090.00,'AF','AFG']

FILENAME='countries.csv'
if ( os.path.exists(FILENAME) == False ):
    with open(FILENAME,'w') as f:
        # creaete a writer object 
        writer = csv.writer(f)
        # write the  header and then write the data 
        writer.writerow(header)
        writer.writerow(data)
else :
    print("File does exist")




# read from the file countries

with open ('countries.csv', 'r') as f :
    csv_reader= csv.reader(f)
    # dont print the header 
    next(csv_reader)
    for line in csv_reader:
        print(line)
    
# wirte these data in an other file data.csv

data = [
        ['Afghanistan',652090.00,'AF','AFG'],
        ['Albania',28748.00,'AL','ALB'],
        ['Algeria',2381741.00,'DZ','DZA']
]


with open ('data.csv','w') as f :
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)


