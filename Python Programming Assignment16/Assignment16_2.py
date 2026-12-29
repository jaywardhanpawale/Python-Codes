# Write a program which contains one function named as ChkSum() which accepts one parameter as number.
# If a number is even it should display "Number is Even" otherwise display "Number is odd" on console.

No = int(input("Enter a number:"))

def ChkSum(No):
    if(No % 2 == 0):
        print("Number is Even.")
    else:
        print("Number is Odd.")

def main():
    ChkSum(No)

if __name__ =="__main__":
    main()