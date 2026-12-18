
class Customer:

    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "email": self.email
        }
