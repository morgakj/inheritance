import random
class Bank:
    def __init__(self, bank_name,bank_type, bank_branches):
        self.bank_name = bank_name
        self.bank_type = bank_type
        self.bank_branches =bank_branches
UBA = Bank("UBA","commercial","jos")
First_bank =Bank("first_bank","commercial","lagos")
Opay =Bank("Opay","MFB","Abuja")
print(First_bank.__dict__)
print(Opay.__dict__)
print(UBA.__dict__)


class Account(Bank):
    def __init__(self, bank_name,bank_type,bank_branches,account_name,account_type, balance):
         super().__init__( bank_name,bank_type,bank_branches)
         self.account_name = account_name
         self.account_type =account_type
         self.account_number =random.randint(1000000000,9999999999)
         self.balance = balance

    def deposit(self, amount):
            if amount >0:
                 self.balance +=amount
                 return self.balance
            else:
                return "invalid amount {amount}"
    def withdraw(self,amount):
        if amount > self.balance:
                return "insuficient amount"
        else:
            self.balance -=amount
            return self.balance
    def check_bal(self):
        return self.balance
    #def transfer(self,target_account,amount):
        #self.deposit(target_account) -self.withdraw(target_account)
just =Account("UBA","commercial","jos","justice","savings",20000)
mosses =Account("First_bank","commercial","Lagos","mosses","current",400000)
print(just.__dict__)
print(mosses.__dict__)
print(just.deposit(300))
print(mosses.withdraw(5000))
print( "mosses ball is :", mosses.check_bal())
print(just.withdraw(40000))
print(just.check_bal())
