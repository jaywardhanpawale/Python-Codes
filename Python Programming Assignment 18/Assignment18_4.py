# Write a program which accepts N numbers from user and stores it into List.
#  Accept one another number from user and return frequency of that number from List.

def Frequency():
    No = int(input("Enter Number of Elements:"))
    Data = []

    for i in range(No):
        num = int(input("Input Numbers:"))
        Data.append(num)

    search = int(input("Enter Element to Search:"))

    count = 0

    for i in Data:
        if i == search:
            count = count + 1

    return count


def main():
    result = Frequency()
    print("Frequency is:", result)


if __name__ == "__main__":
    main()