def checkIfequal(number1,number2):
    if ((number1 ^ number2) != 0):
        print("numbers are diffrent")
    else:
        print("both numbers are same")
number1=int(input("enter your first number : "))
number2=int(input("enter your second number : "))
checkIfequal(number1,number2)