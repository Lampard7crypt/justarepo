def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    c = d[1:]
    return float(c)


def percent_to_float(p):
    q = float(p[:-1])
    return q/100


main()
