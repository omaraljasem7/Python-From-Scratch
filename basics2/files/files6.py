# create a new file, that does not exist before 
import os 
FILENAME ='readme.txt '
with open ('readme.txt',mode='w')as f:
    if os.path.exists(FILENAME):
        print(f'create a new file: {FILENAME}')
    else:
        print(f'could not create the file: {FILENAME}')


