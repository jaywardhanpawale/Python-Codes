#Write a program which accepts N numbers from user and stores it into List.
#Return addition of all prime numbers from that List.
#Main Python file accepts N numbers from user and passes each number
#to ChkPrime() function which is part of our user-defined module named as MarvelousNum.
#Name of the function from main Python file should be ListPrime().

from MarvellousNum import ChkPrime

def ListPrime():
    No = int(input("Enter Number of Elements:"))
    Data = []

    for i in range(No):
        num = int(input("Input Numbers:"))
        Data.append(num)

    sum = 0

    for i in Data:
        if ChkPrime(i):
            sum = sum + i

    return sum


def main():
    result = ListPrime()
    print("Addition of Prime Numbers is:", result)


if __name__ == "__main__":
    main()