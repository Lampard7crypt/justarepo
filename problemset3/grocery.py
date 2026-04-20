a = []
while True:
    try:
        item = input().upper()
        a.append(item)
    except EOFError:
        a = sorted(a)
        for i in sorted(set(a)):
            print(f"{a.count(i)} {i}")
        break
