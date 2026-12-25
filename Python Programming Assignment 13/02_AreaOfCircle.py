radius = int(input("Enter the Area of Circle:"))

def Circle(radius):
    return 3.14*radius*radius
def main():
    Area = Circle(radius)
    print("Area of radius is: ",Area)

if __name__=="__main__":
    main()