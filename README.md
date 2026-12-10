# Python CLI Calculator

A menu-driven command-line calculator built for Task 1 of the Python Developer Internship (Elevate Labs).

## Features
- Addition, subtraction, multiplication, division, modulus and power
- Runs in a loop until you choose to quit
- Handles invalid input, division by zero and very large results
- Calculation history for the current session
- Type `ans` to reuse the last result
- Coloured terminal interface, no external libraries

## How to run
Requires Python 3.6 or later.

```bash
python calculator.py
```

## Screenshot
![Calculator running](screenshot.png)

## Concepts used
- **Functions:** one for each operation
- **Loops:** the main menu and input validation
- **Conditionals:** menu choice handling
- **Dictionary dispatch:** maps each menu option to its function
- **Exception handling:** friendly error messages instead of crashes
