# Customer Data Cleaner

## Project Description
This is a beginner Python project that reads customer details from a CSV file, validates the data, removes invalid records, and saves valid customer details into a JSON file.

## Features
- Reads customer data from CSV files.
- Validates customer name, age, and email.
- Uses Python OOP concepts through a Customer class.
- Saves valid customer records into a JSON file.
- Handles missing files and unexpected errors.
- Logs validation errors in errors.log.

## Project Files
- `main.py` – Main Python program.
- `customer.py` – Customer class.
- `customers.csv` – Sample customer input.
- `cleaned_customers.json` – Cleaned customer output.
- `errors.log` – Error log file.
- `bad_customers_1.csv`, `bad_customers_2.csv`, `bad_customers_3.csv` – Test files containing invalid data.

## How to Run
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

   `python main.py`

4. Enter the CSV filename when prompted.

Example: `customers.csv`

## Expected Output
The program displays the cleaning status and the number of valid customers.

The valid customer records are saved in `cleaned_customers.json`.

## Technologies Used
- Python
- CSV
- JSON
- Logging
- Object-Oriented Programming (OOP)


Learning Git and GitHub as part of my FDE journey.
This project demonstrates basic Git and GitHub collaboration.
