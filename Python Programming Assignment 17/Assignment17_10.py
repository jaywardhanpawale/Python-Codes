# Write a program which accepts a number from user and return Addition of digits in that number.

No = input("Enter a number:")

def main():
    sum = 0
    for i in No:
        sum = sum + int(i)
    print("Addition is:",sum)
if __name__ == "__main__":
    main()