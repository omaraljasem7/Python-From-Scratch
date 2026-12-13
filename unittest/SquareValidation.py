class SquareValidation:
    def __init__(self,length):
        if type(length) not in [int,float]:
            raise TypeError('type of length should be int or float')
        if length <= 0 :
            raise ValueError('length <= 0 ')
        self.length = length

    def area(self):
        return self.length * self.length


# try: 
#     s=SquareValidation(0)
#     print(s.area())
# except Exception as e:
#     print(e)