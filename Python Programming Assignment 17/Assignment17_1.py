# Create a module named Arithmetic which contains 4 functions
# as Add() for addition, Sub() for subtraction, Mult() for multiplication and Div() for division. 
# All functions accept two parameters as numbers and perform the operation.
# Write a Python program which calls all the functions 
# from the Arithmetic module by accepting the parameters from the user.

import Arithmetic
No1 = int(input("Enter First number:"))
No2 = int(input("enter Second Number:"))
def main():
    Ans = Arithmetic.Add(No1,No2)
    print("Addition is:",Ans)

    Ans = Arithmetic.Sub(No1,No2)
    print("Subtraction is:",Ans)

    Ans = Arithmetic.Mult(No1,No2)
    print("Multiplication is:",Ans)

    Ans = Arithmetic.Div(No1,No2)
    print("Division is:",Ans)

if __name__ == "__main__":
    main()