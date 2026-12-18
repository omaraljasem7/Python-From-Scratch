import unittest
from circle import Circle
from math import pi

class TestCircle(unittest.TestCase):
    def test_area(self):
        c= Circle(0)
        self.assertEqual(c.area(),0)
     
    def test_area2(self):
        c=Circle(1)
        self.assertEqual(c.area(),pi)

    def test_area3(self):
            c=Circle(0.1)
            self.assertEqual(c.area(),pi*0.1*0.1)
    


if __name__ == '__main__':
    unittest.main()