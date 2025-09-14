

import random
from enum import Enum

class MessageType(Enum):
    SMS = "sms"
    EMAIL = "email"
    NONE = "none"


class Bank:
        promo_price = 2000
        self.total_banks = []
  

    def __init__(self, name, balance=0, haspromo=False, message_type=MessageType.NONE, admin=False):
        self.all_account =all_account
        self.transaction =transaction
        self.name =name:str
        self.type =type
        self.branch = []
        total_cutomers=[]

      

        if haspromo:
            self.balance += BankAccount.promo_price

    def notify(self, message):
        
        if self.message_type == MessageType.SMS:
            return f"SMS: {message}"
        elif self.message_type == MessageType.EMAIL:
            return f"EMAIL: {message}"
        return ""

    def check_frozen(self):
        if self.frozen:
            return self.notify(f"AC:{self.account_number} is FROZEN. Transaction not allowed.")
        return None

    def deposit(self, amount):
        if (msg := self.check_frozen()):
            return msg
        if amount > 0:
            self.balance += amount
            return self.notify(f"Credit N{amount} To AC:{self.account_number}. Bal:N{self.balance}")
        return self.notify("Deposit amount must be positive.")

    def withdraw(self, amount):
        if (msg := self.check_frozen()):
            return msg
        if 0 < amount <= self.balance:
            self.balance -= amount
            return self.notify(f"Debit {amount} From AC:{self.account_number}. Bal:N{self.balance}")
        return self.notify("Insufficient funds or invalid amount.")

    def transfer(self, target_account, amount):
        if (msg := self.check_frozen()):
            return msg
        if amount <= 0:
            return self.notify("Invalid transfer amount.")

        
        if amount <= self.balance:
            self.balance -= amount
            sender_msg = self.notify(f"Debit N{amount} To AC{target_account.account_number}. Bal:N{self.balance}")

            
            target_account.balance += amount
            receiver_msg = target_account.notify(
                f"Credit N{amount} From AC:{self.account_number}. Bal:N{target_account.balance}"
            )

            return f"{sender_msg}\n{receiver_msg}"
        else:
            return self.notify("Transfer failed: insufficient funds.")

    
    def freeze_account(self, target_account):
        if not self.admin:
            return f"{self.name} is not an admin and cannot freeze accounts."
        target_account.frozen = True
        return f"Admin {self.name} has frozen {target_account.name}'s account."

    def unfreeze_account(self, target_account):
        if not self.admin:
            return f"{self.name} is not an admin and cannot unfreeze accounts."
        target_account.frozen = False
        
        return f"Admin {self.name} has unfrozen {target_account.name}'s account."
total_transaction=total_transaction
number_transaction =total_transaction
    
class Account(Bank):
    def __init__(self, name, type, balance,account_number, total_transaction=NONE)
        self.name =name
        self.type:str =[]
        self.balace =balance
        self.account_number =account_number
        self.transaction_count
        

admin_acc = BankAccount("BankAdmin", admin=True)
justice = BankAccount("justice", 5000, True, MessageType.SMS)
yusuf= BankAccount("yusuf", 3000, message_type=MessageType.EMAIL)

print(justice.deposit(2000))  
print(justice.withdraw(1000))  
print(justice.transfer(yusuf, 1500))  
print(admin_acc.freeze_account(justice))
print(justice.withdraw(500))  
  
