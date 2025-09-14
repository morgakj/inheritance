

class RegForm:
    amount_exp_to_pay =50000
    def __init__(self, first_name,last_name, address, amount):
        self.first_name =first_name
        self.last_name = last_name
        self.address = address
        self.amount_pay_by_stu = 30000
        #self.balance = balance
    def fullname(self):
        return f"{self.first_name} {self.last_name}"
    def balance(self):
        self.amount_exp_to_pay - self.amount_pay_by_stu
        return self.balance
    def check_balance(self):
        if self.balance()==0:
            return "payment complete"
        else:
            return f"the remaining balance is {balance}"
student1 =RegForm("justice","yusuf","jos",3000)
print(student1.__dict__)
print(student1.fullname())
print(student1.balance())
#print(student1.check_balance())

'''
class RegForm:
    amount_expected_to_pay =50_000
    def __init__(self, firstname,lastname,address,amount):
        self.firstname =firstname
        self.lastname = lastname
        self.address = address
        self.amount_by_student =50_000
    
    
    def balance(self):
        return   self.amount_expected_to_pay - self.amount_by_student
    def BalanceMessage(self):
        if self.balance()==0:
            return " fees paid complete"
        else:
            return f"the remaining balance is{joseph.balance()}"
    def Welcome(self):
        return f"welcome to blockfuselab :{joseph.firstname} S"        
    def details(self):
        return f"firstname:{self.firstname}\n lastname:{self.lastname}\n address:{self.address}\n amount:{amount_by_student}"
joseph =RegForm("joseph","samuel","jos",30_00)
Dorcas=RegForm("Dorcas", "john","Kaduna",50_000)

print(joseph.firstname,joseph.lastname,joseph.address,joseph.amount_by_student)
print(Dorcas.firstname,Dorcas.lastname,Dorcas.address,Dorcas.amount_by_student)
print(joseph.balance())
print(Dorcas.Welcome())
print(joseph.BalanceMessage())
'''