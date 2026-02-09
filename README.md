A modern, visually appealing password strength checker with a VS Code-inspired dark theme interface.
 #Features
- Real-time password analysis with visual feedback
- Four security criteria validation:
  - Minimum 8 characters length
  - Both uppercase and lowercase letters
  - Contains numbers
  - Contains special characters
- Interactive strength meter with color-coded progress
- Emoji reactions** based on password strength
- VS Code dark theme styling for a developer-friendly interface

#Installation

1. Install the required package:
pip install -r requirements.txt

Run the application:
python password_checker.py
Usage
Launch the application

Type your password in the input field

Watch real-time feedback:

Progress bar shows strength percentage

Emoji reacts to password quality

Checklist updates with validation results
Color-coded status label indicates security level

Security Criteria
Weak (1/4 criteria): 😟 Red indicator

Fair (2/4 criteria): 😐 Orange indicator

Good (3/4 criteria): 😊 Blue indicator

Ultra Secure (4/4 criteria): 😎 Green indicator

Requirements
Python 3.7 or higher

customtkinter (GUI framework)

No additional dependencies required
Notes
Passwords are evaluated locally only (no network transmission)

No password storage or logging

Designed for educational purposes and personal security awareness

License
Educational use - Part of Prodigy Infotech internship tasks
