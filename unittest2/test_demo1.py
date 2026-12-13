# skip tests 
# using @unittest.skip('reason')
# self.skipTest
# raise unitest.skipTest
#skip test for whole class

import unittest
import sys

#1.
# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)

#     @unittest.skip('Work in Progress')
#     def test_case_2(self):
#         pass


    
# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)

#     def test_case_2(self):
#         self.skipTest('Work in Progress')


# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)

#     def test_case_2(self):
#         raise self.skipTest('Work in progress')

#skip the whole class 

# @unittest.skip('Work in Progress')
# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)

#     def test_case_2(self):
#         self.assertIsInstance(3,int)


# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)
    
#     @unittest.skipIf(sys.platform.startswith('win'),'Run only on not a Mac Os')
#     def test_case_2(self):
#         self.assertIsInstance(3,int)

# skip unless , the opposite of skipIf
class TestDemo(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(1+2,3)

    # skip if Condtion is False 
    @unittest.skipUnless(sys.platform.startswith('win'),'Run only on not a Mac Os')
    def test_case_2(self):
        self.assertIsInstance(3,int)


# skipUnless -> skip if condition False
# skipIf -> skip if condtion True
 
