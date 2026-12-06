'''num=int(input("Enter a number: "))
binary=bin(num)[2:]

ones=0
for i in binary:
    if i=="1":
        ones+=1
    else:
        ones=ones

if ones==1:
    print("The number is a power of 2")
    if num%3==1:
        print("The number is a power of 4")
        if num%7==1:
            print("The number is a power of 8")
        else:
            print("The number is not a power of 8")
    else:
        print("The number is not a power of 4")
else:
    print("The number is not a power of 2")
'''

num1=int(input("Enter a number: "))
exp=int(input("Enter exponent: "))
binar=bin(exp)[2:]

print(f"{num1} raised to {exp} is {num1**exp} and the exponent in binary is {binar}")
