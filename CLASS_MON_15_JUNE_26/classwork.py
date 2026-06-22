import math
from modules import quoitent
from modules import power
from modules import product

while True:
    try: 
        a = float(input("Enter a number: "))
        b = float(input("Enter another number: "))

        if a == 0:
            print("Enter a number between 1-9")
        
        if b == 0:
            print("Enter a number between 1-9")

        if a > b:
            result = quoitent(a, b)
            print(result)
        if b > a:
            result = power(a, b)
            print(result)
        if a == b or b == a: 
            result = product(a, b)
            print(result)
    except:
        print("Enter a valid number")
    
