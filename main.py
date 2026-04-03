def is_leap_year(year: int) -> bool:
    """
    Check if a given year is a leap year.

    Args:
    year (int): The year to check.

    Returns:
    bool: True if the year is a leap year, False otherwise.
    """
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False


def is_valid_date(date: int, month: int, year: int) -> None:
    """
    Validate if the given date is a valid calendar date.

    Args:
        date (int): The day of the month.
        month (int): The month of the year.
        year (int): The year.

    Raises:
        ValueError: If the date is not valid.
    """
    if date not in range(1, 32):
        raise ValueError("Date must be between 1 and 31.")
    if month not in range(1, 13):
        raise ValueError("Month must be between 1 and 12.")
    if year < 2001:
        raise ValueError("Year must be greater than 2000.")
    if month in {4, 6, 9, 11} and date > 30:
        raise ValueError("April, June, September, and November have 30 days.")
    if month == 2:
        if is_leap_year(year):
            if date > 29:
                raise ValueError("Only 29 days in February for leap years.")
        else:
            if date > 28:
                raise ValueError("Only 28 days in February for non-leap years.")


def get_user_date() -> tuple[int, int, int]:
    """Get the user's date input.

    Raises:
        ValueError: If the date is invalid.

    Returns:
        Tuple[int, int, int]: The user's date input.
    """
    userdate: str = input("Enter the date: ")
    for i, e in enumerate(userdate):
        if not e.isnumeric():
            break
    else:
        i = -1  # No break occurred, all characters were numeric
    if i == -1:
        raise ValueError("Invalid date format: No separator found")
    date = userdate.split(userdate[i])
    is_valid_date(int(date[0]), int(date[1]), int(date[2]))
    return int(date[0]), int(date[1]), int(date[2])


def get_day_of_week(
    initialyear: int,
    userdate: int,
    usermonth: int,
    useryear: int,
    days_of_week: list[str],
) -> str:
    """
    Calculate the day of the week for a given date.

    Args:
    initialyear (int): The initial year.
    userdate (int): The user-provided day.
    usermonth (int): The user-provided month.
    useryear (int): The user-provided year.
    days_of_week (List[str]): List of days of the week.

    Returns:
    str: The day of the week.
    """
    gap: int = 0
    for year in range(initialyear, useryear):
        if is_leap_year(year):
            gap += 366
        else:
            gap += 365
    for month in range(1, usermonth):
        if month == 2:
            if is_leap_year(useryear):
                gap += 29
            else:
                gap += 28
        elif month in {4, 6, 9, 11}:
            gap += 30
        else:
            gap += 31
    gap += userdate - 1
    return days_of_week[gap % 7]


def main() -> None:
    """
    Main function to execute the program.
    """
    initialyear: int = 2001
    days_of_week: list[str] = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]
    userdate, usermonth, useryear = get_user_date()

    day_of_week: str = get_day_of_week(
        initialyear, userdate, usermonth, useryear, days_of_week
    )
    print(f"The day of the week is {day_of_week}.")


if __name__ == "__main__":
    main()
