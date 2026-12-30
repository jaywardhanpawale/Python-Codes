# Write a program which accepts N numbers from the user and stores them into a List.
#  Return the minimum number from that List.

def Min():
    No = int(input("Enter a Number:"))
    Data = []

    for i in range(No):
        num = int(input("Input Numbers:"))
        Data.append(num)

    minimum = Data[0]

    for i in Data:
        if i < minimum:
            minimum = i

    return minimum


def main():
    result = Min()
    print("Minimum Number is:", result)


if __name__ == "__main__":
    main()