"""
TASK: Create a ContactBook class.

Requirements:
1. Store contacts in a dictionary (name → phone number).
2. Provide a method to add new contacts.
3. Provide a method to delete contacts.
4. Provide a method to search for a contact by name.
5. Provide a method to show all contacts.

Example Usage:
    book = ContactBook()
    book.add_contact("Alice", "08012345678")
    print(book.search_contact("Alice"))  # "08012345678"
"""
class ContactBook:
    def __init__(self):
       
        self.contact_list ={}
    def add_contact(self,name,number):
        if name not in self.contact_list:
            self.contact_list[name]= number
            return f"{name} was added successfuly"
        else:
            return f"{name} already exist"
    def del_contact(self, name):
        if name in self.contact_list:
            self.contact_list.pop(name)
            return f"{name} was deleted successfully"
        else:
            return f"{name} does not exist"
    def search_contact(self,name):
        if name in self.contact_list:

            return self.contact_list[name]
        else:
            return f"{name} does not exist"
book = ContactBook()
print(book.__dict__)
print(book.add_contact("mary", "090123456789"))
print(book.add_contact("justice", "080222233344"))
print(book.add_contact("john", "0701234566677"))
print(book.add_contact("mummy", "070123456283373"))
print(book.del_contact("mummy"))

print(book.search_contact("mummy"))
print(book.__dict__)

