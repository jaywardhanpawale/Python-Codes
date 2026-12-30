# Write a program which accepts one number from the user and returns its factorial.
No = int(input("Enter a Number:"))


def main():
    fact = 1
    for i in range(1, No + 1):
        fact = fact * i

    print("Factorial is:", fact)

if __name__ == "__main__":
    main()