# Write a program which accepts one number check whether the number is prime or not

No = int(input("Enter a Number:"))

def main():
    count = 0

    for i in range(1,No + 1):
        if No % i ==0:
            count = count + 1

    if count == 2:
        print("Prime Number.")
    else:
        print("not a prime number.")

if __name__ == "__main__":
    main()