length = int(input("Enter the length of rectangle:"))
width = int(input("Enter the width f rectnle:"))

def rectangle(length,width):
    return length*width

def main():
    Area = rectangle(length,width)
    print("The area of rectangle is:",Area)
if __name__=="__main__":
    main()