def calc(a, op ,b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b 
    elif op == "*":
        return a * b
    elif op == "**":
        return a ** b
    elif op == "%":
        if b == 0:
            return "Division by zero is not possible."
        return a % b
    elif op == "/":
        if b == 0: 
            return "Division by zero is not possible."
        return a / b
    return "Invalid operator"
while True:
    try:
        number1 = float(input("first number:"))
        number2 = float(input("second number:"))
        op = input("enter(+, - , * , / , ** , %):")
        if op not in ["+" , "-" , "/" , "*" , "**", "%"]:
            print("Invalid operator")
            continue
        result = calc(number1, op , number2)
        print("result:" , result)
    except ValueError:
        print("please enter number.")

    


    
    