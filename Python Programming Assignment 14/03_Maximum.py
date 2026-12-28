# Write a lambda function which accepts two number and returns Maximum number.

No1 = int(input("Enter first Number:"))
No2 = int(input("Enter Second Number:"))

greater = lambda No1,No2 : No1 if (No1 > No2) else No2

print("The Maximum Number is:",greater(No1,No2))