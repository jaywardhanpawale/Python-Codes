# Write a program which contains one function that accepts one number from the user and 
# return True if it is divisible by 5 otherwise return False

No = int(input("Enter a Number:"))

def check(No):
    if (No % 5 == 0):
        return True
    else:
        return False
    
def main():
    print(check(No))

if __name__ =="__main__":
    main()