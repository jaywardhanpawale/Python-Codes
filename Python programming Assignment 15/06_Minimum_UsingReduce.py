# Write a lambda function using reduce() which accepts a list of numbers and returns the minimum numbers.

from functools import reduce
Minimum = lambda No1,No2 : No1 if(No1 < No2) else No2

def main():
    Data = list(map(int,input("Enter numbers:").split()))

    RData = reduce(Minimum,Data)
    print("The minimum number is:",RData)

if __name__ == "__main__":
    main()