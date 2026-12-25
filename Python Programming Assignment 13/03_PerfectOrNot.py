No = int(input("Enter a number: "))

def Perfect(No):
    sum = 0

    for i in range(1, No):
        if No % i == 0:
            sum = sum + i

    if sum == No:
        return True
    else:
        return False

def main():
    if Perfect(No):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()