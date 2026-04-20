
def main():
    time = input("What time is it? ")
    if convert(time) >= 7 and convert(time) <= 8:
        print("breakfast time")

    elif convert(time) >= 11 and convert(time) <= 13:
        print("lunch time")
    elif convert(time) >= 17 and convert(time) < 19:
        print("dinner time")


def convert(time):
    a, b = time.split(":")
    hours = int(a)
    minutes = int(b)
    return hours + minutes/60

if __name__ == "__main__":
    main()
