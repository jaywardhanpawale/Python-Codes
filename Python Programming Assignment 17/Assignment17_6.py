# Write a program which accepts 1 number and display the pattern

No = int(input("Enter a number:"))
def main():
    for i in range(No):
        for j in range(No - i):
            print("*", end= " ")
        print()

if __name__ == "__main__":
    main()