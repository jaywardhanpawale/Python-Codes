# write a program which accepts one number and display pattern

No = int(input("Enter a number:"))

def main():
    for i in range(No):
        for j in range(No):
            print("*",end="   ")
        print()

if __name__ == "__main__":
    main()