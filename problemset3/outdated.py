dates = [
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
    "December"
]

while True:
    date = input("Date: ")
    try:
        month, day, year = date.split('/')
        month = int(month)
        day = int(day)
        year = int(year)

        if 1 <= month <= 12 and 1 <= day <= 31:
            print(f"{year:04}-{month:02}-{day:02}")
            break
    except ValueError:
        pass
    try:
        if ',' not in date:
            continue

        month_day, year = date.rsplit(',', 1)
        month_name, day = month_day.strip().split()
        day = int(day)
        year = int(year.strip())
        if month_name in dates and 1 <= day <= 31:
            month = dates.index(month_name) + 1
            print(f"{year:04}-{month:02}-{day:02}")
            break
    except (ValueError, IndexError):
        pass
