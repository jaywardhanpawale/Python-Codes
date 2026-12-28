# Write a lambda function which accepts two number and returns Minimum number.

No1 = int(input("Enter First Number:"))
No2 = int(input("Enter Second Number:"))

smaller = lambda No1,No2 : No1 if(No1 < No2) else No2

print("The Minimum Number is:",smaller(No1,No2))