from bank_account import BankAccount
import unittest

# example with any setup and tear down 
#

class TestBankAccount(unittest.TestCase):

    def setUp(self) -> None:
        print('1. Set Up')
        self.bank_account= BankAccount(100)

    #test balance

    def test_balance(self):
        print('2.in test_balance')
        self.assertEqual(100,self.bank_account.balance)

    # test with draw 
    def test_withdraw(self):
        print('2. in test_withdraw')
        self.bank_account.withdraw(50)
        self.assertEqual(50,self.bank_account.balance)


    # test deposit
    def test_deposit(self):
        print('2. in test_deposit')
        self.bank_account.deposit(50)
        self.assertEqual(150,self.bank_account.balance)


    def tearDown(self) -> None:
        print('3. tear Down')
        self.bank_account = None



if __name__ == '__main__':
    unittest.main()