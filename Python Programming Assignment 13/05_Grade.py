Marks = int(input("Enter Your Makrs:"))

def grade(Marks):
    if (Marks >= 75):
        return "Distinction"
    elif (Marks >= 60):
        return "First Class"
    elif (Marks >= 50):
        return "Second Class"
    else:
        return "Fail"

def main():
    print("Display Grade:", grade(Marks))

if __name__ == "__main__":
    main()