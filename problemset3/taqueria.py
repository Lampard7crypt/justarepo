prices = {
    "baja taco": 4.25,
    "burrito": 7.50,
    "bowl": 8.50,
    "nachos": 11.00,
    "quesadilla": 8.50,
    "super burrito": 8.50,
    "super quesadilla": 9.50,
    "taco": 3.00,
    "tortilla salad": 8.00
}

aa = []

while True:
    try:
        entry = input("Item: ").lower()
    except EOFError:
        break

    try:
        aa.append(round(prices[entry], 2))
        print(f"Total: ${sum(aa):.2f}")
    except KeyError:
        continue
