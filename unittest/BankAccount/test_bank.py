from bank_account import BankAccount
import unittest

# example with out any setup and tear down 
# in this example there is redundancy


class TestBankAccount(unittest.TestCase):

    def test_balance(self):
        self.bank = BankAccount(100)
        self.assertEqual(self.bank.balance,100)

    def test_deposit(self):
        # set a bank accnount
        self.bank_account = BankAccount(200)
        # deposit 
        self.bank_account.deposit(50)
        #check 
        self.assertEqual(self.bank_account.balance,250)

    def test_withdraw(self):
        self.bank_account = BankAccount(200)
        # withdraw
        self.bank_account.withdraw(200)
        #check balance
        self.assertEqual(self.bank_account.balance,0)

    def test_withdraw_Exception(self):
        self.bank_account = BankAccount(200)

        with self.assertRaises(ValueError):
            self.bank_account.withdraw(250)


    def test_deposit_Exception(self):
        self.bank_account=BankAccount(10)
        #deposit by amount =0 
        with self.assertRaises(ValueError):
            self.bank_account.deposit(0)

