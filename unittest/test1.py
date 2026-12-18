# Text Fixtures

import unittest


def setUpModule():
    print('Running setUpModule')
def tearDownModule():
    print('Running tearDownModule')

class TestMyModule(unittest.TestCase):
    def test_case_1(self):
        print('test_case_1 Running ')
        self.assertEqual(10,5+5)
    def test_case_2(self):
        print('test_case_2 Running')
        self.assertEqual(0,5-5)
