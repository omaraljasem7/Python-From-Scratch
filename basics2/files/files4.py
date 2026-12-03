# writing contents into other Files 
lines = ['### README.md' , '## HELLO into this file', '#### Test']

with open('README.md',mode='w') as f:
    for line in lines :
        f.write(line)
        f.write('\n')
