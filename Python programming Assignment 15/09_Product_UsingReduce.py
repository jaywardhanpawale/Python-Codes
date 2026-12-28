# write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce
Product = lambda No1,No2 : No1 * No2

def main():
    Data = list(map(int,input("Enter numbers:").split()))

    RData =reduce(Product,Data)
    print("Product of all element is:",RData)

if __name__ =="__main__":
    main()