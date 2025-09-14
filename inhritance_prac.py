class Employee:
    riase_amt =1.0

    def __init__(self, first_name, last_name, pay):
        self.first_name = first_name
        self.last_name = last_name
        self.pay = pay
    def full_name(self):
        return f"{self.first_name}  {self.last_name}"
    def apply_raise(self):
        self.pay = int(self.pay *self.riase_amt)
class Developer(Employee):
    def __init__(self, first_name, last_name, pay, prog_lang):
        super(). __init__(first_name,last_name,pay)
        self.prog_lang = prog_lang
class Manager(Employee):
    def __init__(self, first_name, last_name, pay, employees=None):
        super(). __init__(first_name,last_name,pay)
        self.employees =employees
        if employees == None:
            self.employees =[]
        else:
            self.employees = employees
    def add_employee(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)
        else:
            f"rmployee already exist"
    def remove_employee(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)
        else:
            f"employee not found"
    def print_emps(self, emp):
        for emp in self.employees:
            print("-->",emp.full_name())

dev1 =Developer("morgan","morgak",4000,"python")
emp1= Employee("justice","yusuf",3000)
emp2= Employee("joe","smith",3000)
print(emp1.first_name, emp1.last_name, emp1.pay)
print(emp2.first_name, emp2.last_name, emp2.pay)

dev1 = Developer("Morgan", "Morgak", 4000, "Python")
emp1 = Employee("Justice", "Yusuf", 3000)
emp2 = Employee("Joe", "Smith", 3000)

print(emp1.first_name, emp1.last_name, emp1.pay)
print(emp2.first_name, emp2.last_name, emp2.pay)

mgr1 = Manager("Justice", "Balo", 40000, [dev1])
print(mgr1.first_name)

mgr1.print_emps(dev1)  
mgr1.add_employee(emp2)  
mgr1.print_emps(emp1)

print(dev1.first_name, dev1.last_name, dev1.pay, dev1.prog_lang)

