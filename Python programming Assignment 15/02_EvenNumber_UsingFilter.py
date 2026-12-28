# Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers

Even = lambda No : No % 2 == 0

def main():
    Data = list(map(int,input("Enter Numbers:").split()))

    FData =list(filter(Even,Data))
    print("Even Numbers are :",FData)

if __name__ == "__main__":
    main()