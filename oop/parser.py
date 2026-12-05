import re 
class Parser:
    def __init__(self,text):
        self.text = text

    def email(self):
        # serach for email  omaraljasem@gmail.com or omar.aljasem@gmail.com
        #reg expr [a-zA-Z0-9]+
        # . and _ are allowed
        #@ 
        #[a-z0-9] for gmail
        #.
        #[a-z]{2,3} for de , net or com or org
        match = re.search(r'[a-zA-Z0-9._]+@[a-z0-9\.]+.[a-z]+',self.text)
        if match :
            return match.group(0)
        return None

    def phone(self):
        # number has the form 3-3-3
        # example : 000-000-0000
        match = re.search(r'\d{3}-\d{3}-\d{3,4}',self.text)
        if match:
            return match.group(0)
        return None
    def parse(self):
        return {
            'email':self.email(),
            'phone':self.phone()
        }


class UKParser(Parser):
    #overide phone from Parser to parse UK-Numbers
    def phone(self):
        match = re.search('\+\d{1}-\d{3}-\d{3}-\d{3,4}',self.text)
        if match :
            return match.group(0)
        else:
            return None
        



s1 = 'Contact us via 408-205-5663 or email@test.org'
parser = Parser(s1)

print(parser.email())

print(parser.phone())   
print(parser.parse())

s1 = 'Contact us via 123-456-789 or omar@gmail.org'
parser=Parser(s1)
print(parser.parse())

s2 = 'Contact me via +1-650-453-3456 or email@test.co.uk'

print("............")

ukparser=UKParser(s2)

# print(ukparser.email())
# print(ukparser.phone())

print(ukparser.parse())
print(ukparser.parse()['email'])
print(ukparser.parse()['phone'])
