'''
Types of Error
1. syntaxError: is the error we see when we don't write our code the way python wants, the only solution is to write the correct syntax.
2. exceptionError: happens when you write your code the way python wants but something is missing
3. ZeroDivisionError: is the error you get when you use zero to divde a number
4. valueError: 

ways to catch errors
1. Use the "try and except" block
    try: "let me try this risky operation..."
        #Risky code
    except: "if something goes wrong, do this instead.."
        #Alternation action
    
2. use the "if esle" statement in conjunction with the "try except" block
'''

# syntax error
# for i in range(1, 10)
#     for d in range(2, 19)
#         pass
    

# try:
#     score = float(input("Enter the Scores: "))
#     y = float(input("Enter a number for the division of the score: "))


#     result = score / y
#     print(result)
# except ValueError, ZeroDivisionError:
#     print("Enter a number between 1-9")

list1 = [20, 40, 90, 1000, 302]

user_input = input("Enter a number to be added to the list: ")

try:
    user1 = int(user_input)
    for score in list1:
        add = score + list1
        print(add)
except Exception as e:
    print(f'if something happens: {e}')
    