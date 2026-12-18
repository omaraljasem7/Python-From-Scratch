from square import SquareValid
import unittest

# setup module 
def setUpModule():
    print('Set up Module')
# tear down module 

def tearDownModule():
    print('Tear Down Module')

class TestSquare(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        print('SetUp class')
    @classmethod
    def tearDownClass(cls):
        print('TearDown class')

    # set up method 
    def setUp(self):
        print('Set UP')
    # tear down method
    def tearDown(self):
        print('Tear Down ')
    # test the area 
    def test_area(self):
        print('in test_area')
        s=SquareValid(10)
        self.assertEqual(100,s.area())


# if __name__ == '__main__':
#     unittest.main()