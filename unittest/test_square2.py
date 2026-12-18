import unittest
from SquareValidation import SquareValidation 

class Test_Square(unittest.TestCase):

    def test_type(self):

        with self.assertRaises(TypeError):
            s = SquareValidation('10')

    def test_value(self):
    
        with self.assertRaises(ValueError):
            s = SquareValidation(0)

    def test_calcarea(self):
        s=SquareValidation(10)
        self.assertEqual(100,s.area())
    

if __name__ == '__main__':
    unittest.main()
    
