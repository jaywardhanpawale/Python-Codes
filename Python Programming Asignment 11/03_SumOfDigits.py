No = input("Enter a number:")

def Digits(No):
    sum = 0
    for i in No:
        sum = sum + int(i)
    return sum

def main():
    print("The sum is", Digits(No))

if __name__ == "__main__":
    main()