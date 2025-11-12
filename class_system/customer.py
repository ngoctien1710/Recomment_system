class Customer:
    def __init__(self, customerID, customerName, customerGender, customerAge):
        self.customerID = customerID
        self.customerName = customerName
        self.customerGender = customerGender
        self.customerAge = customerAge
        self.reviewID = []

class CustomerList:

    def __init__(self):
        self.customerlist = []

    def add_customer(self, customer):
        self.customerlist.append(customer)

    def del_customer(self, id):
        for idx, customer in enumerate(self.customerlist):
            if customer.customerID == id:
                del self.customerlist[idx]

    def add_customer_from_dataframe(self, df):
        for d in df.values:
            customer = Customer(d[0], d[1], d[2], d[3])
            self.add_customer(customer)
            
    def search_customer_with_ID(self, ID):
        for customer in self.customerlist:
            if (customer.customerID == ID): return customer
        return False