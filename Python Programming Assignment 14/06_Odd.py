# Write a lambda function which accepts one numbers and returns True if number is odd otherwise false.

No = int(input("Enter a Number:"))

odd = lambda No : True if(No % 2 == 1) else False

print(No,"is",odd(No))

