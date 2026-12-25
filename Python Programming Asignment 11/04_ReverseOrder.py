No = input("Enter a number: ")

def Reverse(No):
    rev = ""
    for i in No:
        rev = i + rev
    return rev

def main():
    print("Reversed number:", Reverse(No))

if __name__ == "__main__":
    main()