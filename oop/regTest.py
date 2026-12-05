import re 

text=r'omaraljasem@gmail.com '
match  = re.search('[a-zA-Z0-9]+@[a-zA-Z]+.(com|org|net)',text)


if match:
    print(match.group(0))
else:
    print('no match found')


# text ='omar 123 Test omar 123456'
# # we want to serach for the first occurance of 3 numbers 
# mathch = re.search()