# assertIsNot  true if x != y 
# assertIs  true if x == y 


import unittest 


class TestInteger (unittest.TestCase):
    def test_equal(self):
        x=10
        y=10
        self.assertIs(x,y)
    
    def test_equal2(self):
        x=10
        y=20
        self.assertIsNot(x,y)



if __name__ == '__main__':
    unittest.main()