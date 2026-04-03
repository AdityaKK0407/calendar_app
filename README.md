# Calendar App - Day of Week Calculator

A simple Python CLI application that calculates the day of the week for any given date.

# Table of Contents

- [About](#about)
- [Features](#features)
- [How to Run](#how-to-run)
- [Date Format](#date-format)

# About

This program takes a date as input (in `DD/MM/YYYY` or `DD-MM-YYYY` format) and determines which day of the week it falls on. It starts counting from January 1, 2001 (which is a Monday) and calculates the day based on the number of days elapsed.

# Features

- Validates user input for date, month, and year
- Supports leap year calculations
- Handles month-specific day limits (28-31 days)
- Calculates day of the week for any date from 2001 onwards

# How to Run

## Prerequisites

- Python 3.9 or higher

## Running the Application

1. Clone or download the repository
2. Navigate to the project directory
3. Run the program:
```bash
python main.py
```
4. Enter a date in the format `DD/MM/YYYY` (e.g., `15/01/2024`)
5. The program will output the day of the week

## Example

```
Enter the date: 15/01/2024
The day of the week is Monday.
```

# Date Format

The program accepts dates in the following format:
- `DD/MM/YYYY` (e.g., 15/01/2024)
- `DD-MM-YYYY` (e.g., 15-01-2024)

Any non-numeric character can be used as a separator.
