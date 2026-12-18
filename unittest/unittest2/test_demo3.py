import unittest
import sys
# print(sys.platform)

class TestDemo(unittest.TestCase):
    def test_demo_1(self):
        self.assertEqual(1+2,3)


    # skip if condtion is True  , os is darwin -> function wiil be skipped 
    @unittest.skipIf(sys.platform.startswith('darwin'), 'Work in Progress, Don\'t run on Mac')
    def test_demo_2(self):
        self.assertEqual(1+1,2)

class TestDemo(unittest.TestCase):
    def test_demo_1(self):
        self.assertEqual(1+2,3)


    # skip if condtion is False, condtion is True , will not be skipped  
    @unittest.skipIf(sys.platform.startswith('darwin'), 'Work in Progress, Don\'t run on Mac')
    def test_demo_2(self):
        self.assertEqual(1+1,2)