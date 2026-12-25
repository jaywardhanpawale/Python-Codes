No = int(input("Enter The Number:"))

def Prime(No):
    if(No < 1):
        return False

    for i in range(2,No):
        if (No % 1 == 0):
            return False
    return True
def main():
    if Prime(No):
        print("Prime Number.")
    else:
        print("Not a Prime Number.")

if __name__ == "__main__":
    main()