print ("Hello, Welcome!!!")
print ("This is a simple arithmetic calculator...")
print ("\\ and % calculations provides the whole number and reminder part of a division, respectively")
print ("Please enter the numbers and operation you want to perform \n")
print ("Enter q at any point to quit \n")

operations = ["+", "-", "*", "/", "//", "%"]
while True:
    try:
        num1 = input("Enter the first num: ")
        if num1 == 'q':
            break
        else:
            num1 = float(num1)
        operand = input("Enter the operation +, -, *, /, //, or %: ")
        if operand == 'q':
            break

        while operand not in operations:
            print ("Please enter a valid operation: +, -, *, /, //, or % ")
            operand = input("Enter the operation again... +, -, *, /, //, or %: ")

        num2 = input("Enter the second num: ")
        if num2 == 'q':
            break
        else:
            num2 = float(num2)

        if (operand == "/" or operand == "//" or operand == "%") and num2 == 0:
            while num2 == 0:
                print ("Error: Division by zero is not allowed")
                num2 = float(input("Enter the second num again: "))
        
        if operand == "+":
            result = num1 + num2
            print( num1, operand, num2, "=", result)
        elif operand == "-":
            result = num1 - num2
            print( num1, operand, num2, "=", result)
        elif operand == "*":
            result = num1 * num2
            print( num1, operand, num2, "=", result)
        elif operand == "//":
            result = num1 // num2
            print( num1, operand, num2, "=", result)
        elif operand == "%":
            result = num1 % num2
            print( num1, operand, num2, "=", result)
        else:
            result = num1 / num2
            print( num1, operand, num2, "=", result)
    except ValueError:
        print ("Error: Please enter a number or q to quit...")