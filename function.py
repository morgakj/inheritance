class TicketPlatform:
    def __init__(self,name, number_ticket):
        self.name =name
        self.number_ticket =number_ticket
    def purchase_ticket(self, number):
        if number <= self.number_ticket:
            self.number_ticket -=number
            return f"the purchase tickect is {number}"
        else:
            return f"the purchase ticket is out of range"
    def get_ticket(self):
        return f" the remaining ticket is {self.number_ticket}"
