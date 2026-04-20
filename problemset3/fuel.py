def main():
    while True:
        try:
            fraction = input("Fraction: ")
            percent = convert(fraction)
            print(gauge(percent))
            break
        except (ValueError, ZeroDivisionError):
            pass

def convert(fraction):
    try:
        num, den = fraction.split('/')
        num = int(num)
        den = int(den)
    except ValueError:
        raise ValueError

    if den == 0:
        raise ZeroDivisionError
    if num > den:
        raise ValueError
    if num < 0:
        raise ValueError

    percent = num / den
    return round(percent * 100)


def gauge(percent):
    if percent <= 1:
        return "E"
    elif percent >= 99:
        return "F"
    else:
        return f"{percent}%"


if __name__ == "__main__":
    main()
