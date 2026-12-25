No = input("Enter a number: ")

def Palindrome(No):
    rev = ""
    for i in No:
        rev = i + rev
    return No == rev

def main():
    if Palindrome(No):
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()