import os 

wd = os.getcwd()
#print(wd)

# walk 

# for root,dirs,files in os.walk(wd):
#     print(root)
#     print('length of files : ' ,len(files))
#     for file in files :
#         print (os.path.join(wd,file))


txtList =[]

for root,dirs,files in os.walk(wd):
    for file in files:
        if file.endswith('.txt'):
            txtList.append(file)
print(txtList)


# only the csv files 







csv_files = []
for root, dirs, files in os.walk(os.getcwd()):
    for file in files :
        if file.endswith('.csv'):
            csv_files.append(os.path.join(root,file))


for index,file in enumerate(csv_files):
    print(f"{index} -> {file}")
    