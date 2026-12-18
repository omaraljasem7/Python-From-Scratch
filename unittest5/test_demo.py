import unittest

class TestNone(unittest.TestCase):
    def test_none(self):
        message = None
        self.assertIsNone(message)

    # test is not none 
    def test_notNone(self):
        message= 'Hello'
        self.assertIsNotNone(message)

    # test if sth is True 

    def test_true(self):
        # every thing that has a value is Truthy
        message = True
        self.assertTrue(message)

    def test_false(self):
        empty_list=[]
        self.assertFalse(empty_list)

    #assertIn 

    def test_In(self):
        list=[1,2,3]
        self.assertIn(1,list)
    def test_NotIn(self):
        list =[1,2,3]
        self.assertNotIn(4,list)


