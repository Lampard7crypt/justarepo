import re
def main():
    print(convert(input("Hours: ")))

def parse_time(time_str):
    match = re.match(r"(\d{1,2})(?::(\d{2}))?\s{1}(AM|PM)", time_str.strip(), re.IGNORECASE)
    if not match:
        raise ValueError
    hour = int(match.group(1))
    minute = int(match.group(2)) if match.group(2) else 0
    if minute >= 60:
        raise ValueError
    period = match.group(3).upper()
    if period == "PM" and hour != 12:
        hour += 12
    if period == "AM" and hour == 12:
        hour = 0
    return f"{hour:02}:{minute:02}"

def convert(s):
    try:
        start, end = s.split(" to ")
        start_24 = parse_time(start)
        end_24 = parse_time(end)
        return f"{start_24} to {end_24}"
    except Exception:
        raise ValueError
    return f"{hour1:02d}:{min1:02d} to {hour2:02d}:{min2:02d}"
if __name__ == "__main__":
    main()
