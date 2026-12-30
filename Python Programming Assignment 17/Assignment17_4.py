# Write a program which accepts one number and return addition of its factorial

No = int(input("Enter a number:"))

def main():
    sum = 0
    for i in range(1, No):
        if No % i == 0:
            sum = sum + i
    print("Addition is:",sum)
if __name__ == "__main__":
    main()