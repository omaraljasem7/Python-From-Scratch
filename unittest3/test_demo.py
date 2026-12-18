import unittest

from main import add 

class TestMain(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(1,2),3)

    def test_add_floats(self):
        self.assertNotEqual(add(0.1,0.2),0.3)

    def test_add_almost(self):
        self.assertAlmostEqual(add(0.1,0.2),0.3,places=7)
