# append some line int the README.md files 

lines = ['#### Test 1', '##### Test 2']
with open('README.md',mode='+a') as f:
    for line in lines : 
        f.write(line)
        f.write('\n')

