# Write a lambda function using reduce() which accepts a list of numbers and returns the maximum numbers.

from functools import reduce
Maximum = lambda No1,No2 : No1 if(No1 > No2) else No2

def main():
    Data = list(map(int,input("Enter numbers:").split()))

    RData = reduce(Maximum,Data)
    print("The maximum number is:",RData)

if __name__ == "__main__":
    main()