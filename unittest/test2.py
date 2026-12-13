import unittest


# setUpModule 
# tearDownModule

def setUpModule():
    print('Set up Module')

def tearDownModule():
    print('Tear down Module')
class Test_MyModule(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print('Set up class')
    @classmethod
    def tearDownClass(cls):
        print('tear down class')

    def test_case_1 (self):
        self.assertEqual(10,5+5)

    def test_case_2 (self):
        self.assertEqual(0,5-5)
    