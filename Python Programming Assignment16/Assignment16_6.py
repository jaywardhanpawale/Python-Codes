# Write a program which accepts number from the user and 
# Check whether that number is positive or negative or zero

No = int(input("Enter a Number:"))

def check(No):
    if(No > 0):
        print("Positive Number.")
    elif (No < 0):
        print("Negative Number.")
    else:
        print("Number is zero.")
    return

def main():
    check(No)

if __name__ == "__main__":
    main()
