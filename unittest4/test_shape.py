import unittest
from shape import Shape
from square import Square
from circle import Circle
class TestInstance(unittest.TestCase):

    def setUp(self):
        self.square=Square(3)
    def test_isInstance(self):
        self.assertIsInstance(self.square,Square)

    def test_isInstance2(self):
        self.assertIsInstance(self.square,Shape)


    def test_isInstance3(self):
        self.assertIsInstance(self.square,object)

    def test_isInstance4(self):
        # square is not instance of Circle
        self.assertNotIsInstance(self.square,Circle)

    # cls parameter as a Tuple , True only if square is an instance of both
    # demo 

    def test_isInstance5(self):
        self.assertIsInstance(self.square,cls=(Shape,Square))


