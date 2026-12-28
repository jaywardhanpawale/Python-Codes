# Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

square = lambda No : No * No

def main():
    Data = list(map(int, input("Enter numbers: ").split()))
    print("Input Data:",Data)

    MData =list(map(square,Data))
    print("Square are :",MData)

if __name__ == "__main__":
    main()