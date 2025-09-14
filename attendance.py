"""
TASK: Create an AttendanceRegister class.

Requirements:
1. The class should allow marking a student as present or absent.
2. Store attendance records in a dictionary where the student's name is the key.
3. Provide a method to check if a student was present or absent.
4. Provide a method to display the full register.

Example Usage:
    register = AttendanceRegister()
    register.mark_present("John")
    register.mark_absent("Mary")
    print(register.get_status("John"))   # "Present"
    print(register.show_register())      # {"John": "Present", "Mary": "Absent"}
"""
class AttendanceRegister:
    def __init__(self):
        self.student_record ={}
    def register(self, name):
        if name not in self.student_record:
            self.student_record[name] ="absent"
            #return self.student_record
            #student_record["Alice"] ="absent"
        else:
            return "student {name} already exist can not be registered!"
    def mark_present(self,name):
        if name in self.student_record:
            self.student_record[name]="present"
        else:
            return f"student {name} does not exist"
    def mark_absent(self, name):
        if name  in self.student_record:
            self.student_record[name] ="absent"
            return self.student_record
        else:
            return "student not found in the record"
    def get_status(self,name):
        for name in self.student_record.values():
            return f"{name}"
    def  show_register(self):
        return self.student_record
register =AttendanceRegister()
print(register.__dict__)


register.register("justice")
register.register("Alice")
register.mark_present("justice")
register.mark_absent("Alice")
print(register.get_status("Alice")) 
#print(register.get_status("Alice"))
print(register.show_register())    
