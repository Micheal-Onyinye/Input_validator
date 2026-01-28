# Input Validator Module

A simple Python, terminal-based module for validating user inputs.  
This project focuses on proper input validation and clean error handling, which are core responsibilities of backend engineers.


## Features

### Email Validation
- Checks whether an email address is in a valid format (e.g. `user@example.com`)
- Returns clear error messages for invalid emails

### Password Validation
- Enforces a minimum password length
- Requires:
  - At least one uppercase letter
  - At least one lowercase letter
  - At least one digit
  - At least one special character
- Provides user-friendly feedback when requirements are not met

### Integer Validation
- Validates that user input is a whole number
- Optionally ensures the number is positive
- Prevents crashes caused by invalid numeric input

### Interactive Terminal Interface
- Prompts users for input via the terminal
- Repeats until valid input is provided
- Displays clean, readable error messages

---

## Project Structure

input_validator/
│
├── main.py # Entry point for the terminal program
├── validators/ # Input validation logic
│ ├── email_validator.py
│ ├── password_validator.py
│ └── integer_validator.py
└── utils/
└── patterns.py # Regex patterns and shared constants



## How to Run and Usage

1. Clone the repository:
```bash
git clone <your-repo-url>
Navigate into the project directory:
```bash
cd input_validator

2. Run the program:
```bash
python main.py