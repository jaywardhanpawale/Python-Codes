# Write a program which accepts N numbers from the user and stores them into a List.
#  Return the maximum number from that List.

def Max():
    No = int(input("Enter a Number:"))
    Data = []

    for i in range(No):
        num = int(input("Input Numbers:"))
        Data.append(num)

    maximum = Data[0]

    for i in Data:
        if i > maximum:
            maximum = i

    return maximum


def main():
    result = Max()
    print("Maximum Number is:", result)


if __name__ == "__main__":
    main()