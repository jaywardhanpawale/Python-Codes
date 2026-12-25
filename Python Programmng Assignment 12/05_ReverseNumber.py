No = int(input("Enter a number: "))

def Numbers(No):
    for i in range(No, 0, -1):
        print(i)

def main():
    Numbers(No)

if __name__ == "__main__":
    main()