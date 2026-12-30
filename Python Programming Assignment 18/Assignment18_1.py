# Write a program which accepts N numbers from the user and stores them into a List. 
# Return the addition of all elements from that List.

def Add():
    No = int(input("Enter a Number:"))
    total = 0
    Data = []

    for i in range(No):
        num = int(input("Input Numbers:"))
        Data.append(num)

    for i in Data:
        total = total + i

    return total


def main():
    result = Add()
    print("Addition is:", result)


if __name__ == "__main__":
    main()