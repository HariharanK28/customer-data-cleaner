
class Customer:

    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)

    # Convert customer object into dictionary
    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "email": self.email
        }


# Create customer objects

customer1 = Customer("Arun", 25, "arun@gmail.com")

customer2 = Customer("Priya", 28, "priya@gmail.com")


# Display customer details

print("Customer 1:")
customer1.display_details()

print("\nCustomer 2:")
customer2.display_details()


# Convert object into dictionary

print("\nCustomer 1 as dictionary:")
print(customer1.to_dict())
