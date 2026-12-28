#write a lambda function using a filter() which accepts a list of numbers and returns a list of numbers divisible by 3 & 5.

Even = lambda No : No % 3 == 0 and No % 5 == 0

def main():
    Data = list(map(int,input("Enter Numbers:").split()))

    FData =list(filter(Even,Data))
    print("Even Numbers are :",FData)

if __name__ == "__main__":
    main()