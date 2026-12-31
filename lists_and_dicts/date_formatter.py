"""Turn a numeric date into words by looking up values in a tuple."""

MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)

# One ending for each day from 1 to 31.
DAY_ENDINGS = (
    ["st", "nd", "rd"] + 17 * ["th"] + ["st", "nd", "rd"] + 7 * ["th"] + ["st"]
)


def format_date(year, month, day):
    """Return a date such as 'May 14th, 2020'.

    Raises ValueError if the month or day is out of range.
    """
    if not 1 <= month <= 12:
        raise ValueError("Month must be between 1 and 12.")
    if not 1 <= day <= 31:
        raise ValueError("Day must be between 1 and 31.")

    # Lists and tuples start at 0, so subtract 1 to find the right item.
    return f"{MONTHS[month - 1]} {day}{DAY_ENDINGS[day - 1]}, {year}"


def main():
    """Ask for a date and print it in words."""
    try:
        year = int(input("Year: "))
        month = int(input("Month (1-12): "))
        day = int(input("Day (1-31): "))
        print(format_date(year, month, day))
    except ValueError as error:
        print(f"That date isn't valid: {error}")


if __name__ == "__main__":
    main()
