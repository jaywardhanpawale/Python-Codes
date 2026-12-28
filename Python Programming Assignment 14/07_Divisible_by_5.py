# Write a lambda function which accepts one number and returns true if divisible by 5

No = int(input("Enter a number:"))

num = lambda No : True if(No % 5 == 0) else False

print(No,num(No))

