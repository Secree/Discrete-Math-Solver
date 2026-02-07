try:
    print("\n")
    num1 = float(input("Please input value of num1: "))
    num2 = float(input("Please input value of num2: "))

    result = num1/num2

    print("The answer is: ", result)


except:
    print("\n\nError: num1 and num2 cannot be a character.")


finally:
    print("\n\nWag kalimutan yung PACK.")