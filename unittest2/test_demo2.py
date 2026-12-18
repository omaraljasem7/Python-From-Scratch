import unittest

# 1st unittest.skip() decorator
# 2nd self.skipTest()
# 3rd raise unittest.SkipTest()
# 4th skip the complete class


# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)
#     def test_case_2(self):
#         self.assertEqual(1+2,3)



# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)
#     @unittest.skip('Work In Progress')
#     def test_case_2(self):
#         self.assertEqual(1+2,3)

# 2nd method

# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)
#     def test_case_2(self):
#         self.skipTest('Work in progress')



#3rd method
# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)
#     def test_case_2(self):
#         raise unittest.SkipTest('Work in Progress')


#4th method skip the class completly
# @unittest.skip('Work in Progress')
# class TestDemo(unittest.TestCase):
#     def test_case_1(self):
#         self.assertEqual(1+2,3)
#     def test_case_2(self):
#         self.assertEqual(3+4,7)


