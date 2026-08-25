# Days Passed Calculator
# This program calculates the number of days
# that have passed since the beginning of a Gregorian year.

while True:
    year = int(input("Please enter the year: "))
    month = int(input("Please enter the month: "))
    day = int(input("Please enter the day: "))

    # Check if the month is valid
    if month < 1 or month > 12:
        print("Invalid month! Please enter a number between 1 and 12.")
        continue

    # Check if the year is a leap year
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        leap_year = True
    else:
        leap_year = False

    # Number of days in each month
    if month == 2:
        max_day = 29 if leap_year else 28
    elif month in [4, 6, 9, 11]:
        max_day = 30
    else:
        max_day = 31

    # Check if the day is valid
    if day < 1 or day > max_day:
        print(f"Invalid day! Please enter a number between 1 and {max_day}.")
        continue

    break


# Calculate the number of days passed
days_passed = day

for m in range(1, month):
    if m == 2:
        days_passed += 29 if leap_year else 28
    elif m in [4, 6, 9, 11]:
        days_passed += 30
    else:
        days_passed += 31


print(f"\n{days_passed} days have passed since the beginning of {year}.")