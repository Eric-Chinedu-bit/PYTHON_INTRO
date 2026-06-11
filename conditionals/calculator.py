"""
1.  Take Num1 and Num2
2. Take an input asking the user what operation to perform
3. Check if the selected option exits and carry out the arithmetic operation 
"""

print("Welcome to Ricky's Calculator!!!")

num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

print("Select an option below:\nA)Addition\nB)Substraction\nC)Division\nD)Multiplication")

option = input("==>").upper()

if option == "A":
    print(f'The sum of {num1} and {num2} is {num1 + num2}')
elif option == "B":
    print(f'The Difference between {num1} and {num2} is {num1 - num2}')
elif option == "C":
    print(f'The Quotient of {num1} and {num2} is {num1 / num2}')
elif option == "D":
    print(f'The Product of {num1} and {num2} is {num1 * num2}')
else:
    print(f'Invalid option') #... means to enter a valid number.