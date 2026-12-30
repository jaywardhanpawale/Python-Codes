# Write a program which accepts 1 number and display the pattern
No = int(input("Enter a Number:"))

def main():
    for i in range(1,No + 1):
        for j in range(1,i + 1):
            print(j,end="  ")
        print()

if __name__ == "__main__":
    main()