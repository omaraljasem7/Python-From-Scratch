import os 

# create a file  test.txt 
try :
    if (os.path.exists('test.txt') == False):
        with open ('test.txt','w') as f:
            f.write('')
    else :
        print('File exists')
except Exception as e:
    print(e)

# rename a  file  
othername ='test2.txt'
if (os.path.exists('test.txt') == True):
    os.rename('test.txt',othername)


    
#remove the file test.txt

if (os.path.exists(othername) == True):
    os.remove(othername)


# rm a folder 

cwd = os.getcwd()
print(f"current wd = {cwd}")

# change directory 
os.chdir('/Users/omar/Desktop/programming/python/basics2')
print(os.getcwd())

# change to the current wd 
os.chdir (os.path.join(os.getcwd() ,'files'))

print(os.getcwd())

cwd = os.getcwd()
pc= cwd.split()

fp = os .path.join('temp','python')
print(fp)


print (f"cwd = {cwd}")
print (f"is {cwd} a dir?  = {os.path.isdir(cwd)}")
print (f"is {cwd} a file?  = {os.path.isfile(cwd)}")

otherDir = os.path.join(
    '/Users/omar/Desktop/programming/python/basics2/files',
    'temp','python')
print(otherDir)

# if path does not exist , create a direcotry 

# if not os.path.exists(otherDir):
#     os.makedirs(otherDir)

# create a file in the created directory 
fileDir = os.path.join(otherDir,'text.txt')
if not os.path.exists(fileDir):
    with open(fileDir,'w') as f:
        f.write('')

# rename other directory 
newDir ='/Users/omar/Desktop/programming/python/basics2/files/temp/python3'
print(newDir)
# if os.path.exists(otherDir):
#     os.rename(otherDir,newDir)



# remove a direcotry 

if os.path.exists(otherDir):
    os.rmdir(otherDir)
