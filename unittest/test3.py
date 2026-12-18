import unittest

class TestMyModule(unittest.TestCase):
    def setUp(self):
        print('set up')
    def tearDown(self):
        print('tear down')

    def test_case1(self):
        print('test 1 ')
        self.assertEqual(10,5+5)

    def test_cas21(self):
        print('test 2')
        self.assertEqual(0,5-5)