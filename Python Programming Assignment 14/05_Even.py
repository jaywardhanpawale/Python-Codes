# Write a lambda function which accepts one numbers and returns True if number is even otherwise false.
No = int(input("Enter a number:"))

even =lambda No : True if(No % 2 == 0) else False

print(No,"is",even(No))
