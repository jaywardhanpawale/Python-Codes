#write a lambda function using a filter() which accepts a list of numbers and returns the count of even numbers.

Even = lambda No : No % 2 == 0

def main():
    Data = list(map(int,input("Enter a Number:").split()))

    FData =list(filter(Even,Data))
    print("Even Numbers are :",FData)
    print("Count of Even Numbers are:",len(FData))

if __name__ == "__main__":
    main()