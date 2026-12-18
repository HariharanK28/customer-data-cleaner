
from customer import Customer
import csv
import json
import logging

# Configure error logging
logging.basicConfig(
    filename="errors.log",
    level=logging.ERROR,
    format="%(levelname)s:%(message)s"
)

valid_customers = []

# Step 1: Select CSV file
filename = input("Enter CSV filename: ").strip()

# Step 2: Read CSV
try:
    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        # Step 3: Validate customers
        for customer in reader:
            name = (customer.get("name") or "").strip()
            age = (customer.get("age") or "").strip()
            email = (customer.get("email") or "").strip()
            

            if not name:
                logging.error("Missing name")
                continue

            if not age.isdigit():
                logging.error(f"Invalid age for {name}")
                continue

            if "@" not in email or "." not in email:
                logging.error(f"Invalid email for {name}")
                continue

            # Create Customer object
            customer = Customer(name, int(age), email)
            valid_customers.append(customer)

    # Step 4: Convert objects into dictionaries
    customer_data = []

    for customer in valid_customers:
        customer_data.append(customer.to_dict())

    # Step 5: Save JSON
    with open("cleaned_customers.json", "w") as file:
        json.dump(customer_data, file, indent=4)

    print("Cleaning completed!")
    print("Total valid customers:", len(valid_customers))


except FileNotFoundError:
    logging.error(f"{filename} file not found")
    print(f"Error: {filename} file not found!")

except Exception as error:
    logging.error(f"Unexpected error: {error}")
    print("Something went wrong. Check errors.log")
