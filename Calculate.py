num1 = int(input("Enter your first number:"))
num2 = int(input("Enter your second number:"))

opration = input("Enter opration (+,-,*,/):")

if opration == "+": 
    result = num1 + num2
    print("result", result)

elif opration == "-":
    result = num1 - num2
    print("result", result)
elif opration == "*":
     result =  num1 * num2
     print("result", result)
elif opration == "/":
    if num2 != 0:
        result = num1 / num2
        print("result", result) 
    else:
         print("division cannot divide by 0: ")

else:
    print("Please choose the operators")
