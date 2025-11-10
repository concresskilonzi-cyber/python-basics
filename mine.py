num1=int(input("enter the first number:"))
num2=int(input("enter the second number:"))
num3=int(input("enter the third number:"))

if num1>num2 and num1>num3:
    print(f"{num1} is the gratest among the three numbers")
else:
    print(f"{num1} is not the gratest among the three numbers")
if num1<num2 and num3<num2:
    print(f"{num2} is the gratest among the three numbers")
else:
    print(f"{num2} is not the gratest among the three numbers")
if num3>num2 and num3>num2:
    print(f"{num3} is the gratest among the three numbers")
else:
    print(f"{num3} is not the gratest among the three numbers")

