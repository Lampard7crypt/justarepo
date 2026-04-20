names = []
while True:
    try:
        b = input()
        names.append(b)
        continue
    except EOFError:
        break
if len(names) == 1:
    for i in names:
        print(f"Adieu, adieu, to {i}")
if len(names) == 2:
    print(f"Adieu, adieu, to {names[0]} and {names[1]}")
if len(names) > 2:
    result = ", ".join(names[:-1])
    print(f"Adieu, adieu, to {result}, and {names[-1]}")
