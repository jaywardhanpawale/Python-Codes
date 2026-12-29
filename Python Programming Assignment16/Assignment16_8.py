# Write a program which accepts number from the user and print that number of "*" on the Screen

No = int(input("Enter a Number:"))

def display(No):
    for i in range(No):
        print("*",end=" ")

def main():
    display(No)

if __name__ =="__main__":
    main()