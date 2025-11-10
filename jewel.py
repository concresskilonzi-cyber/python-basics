num1=int(input("enter your first number:"))
num2=int(input("enter your second number:"))
num3=int(input("enter your third number:"))
if num1>num2 and num1>num3:
    print(f"{num1} is greater than {num2}")
    print(f"{num3} is greater than {num2}")
    print(f"{num3} is greater than {num1}")
elif num2>num1 and num2>num3:
    print(f"{num2} is greater than {num1}")
    print(f"{num3} is greater than {num2}")
    print(f"{num3} is greater than {num1}")
else:
    print(f"{num1} is greater than {num2}")
    print(f"{num3} is greater than {num1}")
    print(f"{num3} is greater than {num2}")

# logic operator
    print(num1==num2)
    print(num1==num3)
    print(num1!=num2)
    print(num1!=num3)
    print(num1>num2)
    print(num1>num3)
    print(num1<num2)
    print(num1<num3)
    print(num1<=num2)
    print(num1<=num3)
    print(num1>=num2)
    print(num1>=num3)
