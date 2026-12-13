class SquareValid ():
    def __init__(self,length):
        if type(length) not in [int ,float]:
            raise TypeError('Type of length  is not is or float !! ')
        if length <=0 :
            raise ValueError('length can not 0 or < 0 !!!')
        self.length = length
    def area(self):
        return self.length * self.length

