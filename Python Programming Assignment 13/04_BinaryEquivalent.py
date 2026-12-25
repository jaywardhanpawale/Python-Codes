No = int(input("Enter a number: "))

def Binary(No):
    binary = ""

    while No > 0:
        i = No % 2
        binary = str(i) + binary
        No = No // 2

    return binary

def main():
    print("Binary equivalent:", Binary(No))

if __name__ == "__main__":
    main()