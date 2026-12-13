import unittest
from square import Square

class Test_Square(unittest.TestCase):
    def test_area(self):
        s = Square(6)
        self.assertEqual(36, s.area())

if __name__ == '__main__':
    unittest.main()