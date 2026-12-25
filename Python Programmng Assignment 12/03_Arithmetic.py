No1 = int(input("Enter No1:"))
No2 = int(input("Enter No2:"))

def Addition(No1,No2):
    return No1 + No2

def Subtraction(No1,No2):
    return No1 - No2
def Multiplication(No1,No2):
    return No1 * No2
def Division(No1,No2):
    return No1/No2

def main():
    print("Addiion is:",Addition(No1,No2))
    print("Subtractin is:",Subtraction(No1,No2))
    print("Multiplication is:",Multiplication(No1,No2))
    print("Division is:",Division(No1,No2))

if __name__ == "__main__":
    main()