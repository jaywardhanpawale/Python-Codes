# Write a program which contains one function named Add() 
# which accepts two number from user and return addition of that two number.

No1 = int(input("Enter First Number:"))
No2 = int(input("Enter Second Number:"))

def Add(No1,No2):
    return No1 + No2

def main():
    print("The Addition is:",Add(No1,No2))

if __name__ =="__main__":
    main()