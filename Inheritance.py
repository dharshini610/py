""""single inheritance : one class property and
functions are accesed by another class"""
class Nokia:  # baseclass
    company = "Nokia India"
    website = "www.nokia-india.com"

    def contact_details(self):
        print("Address : shivaji nagar,bangalore")

        
class Nokia1100(Nokia):#dervied class
    def __init__(self):
        self.name = "Nokia 1100"
        self.year = 1983
    def product_details(self):
        print("Name     : ", self.name)
        print("year     : ", self.year)
        print("Company     : ", self.company)
        print("Website    : ", self.website)

mobile = Nokia1100()
mobile.product_details()
    


