def main():
    word = input()
    print(shorten(word))

def shorten(word):
    a = []
    for letter in word:
        if letter in ['a', 'e', 'i', 'o' ,'u', 'A', 'E', 'I', 'O' ,'U']:
            continue
        else:
            a.append(letter)
    return "".join(a)


if __name__ == "__main__":
    main()
