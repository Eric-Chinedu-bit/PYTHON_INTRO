# price = 100
# tax = 0.50
# text = f"the price of the ball is {price+(price*tax)}naira"
# print(text)

# x =10
# print(x >3 and x <15) #The "and" operator is a logical operator that returns True if both conditions on either side of it are true. In this case, it checks if x is greater than 3 and less than 15. Since x is 10, both conditions are true, so the output will be True.
# print(x >3 or x <9) #The "or" operator is a logical operator
# print(not(x>15 or x<9)) #The "not" operator is a logical operator that negates the result of a condition. In this case, it checks if x is greater than 5 and less than 15, which is true since x is 10. However, the "not" operator will negate this result, so the output will be False.
# x = y ="boy"
# print(x is y) #The "is" operator is used to compare the identity of two objects. In this case, it checks if x and y refer to the same object in memory. Since both x and y are assigned the value 5, they do refer to the same object, so the output will be True.

# list1 = ["banana", "apple", "orange"]

# print(type(list1))
# print(list1[1])

# import json

# x = '{ "name_1":"Eric", "nick_name":"Ricky", "hobby_1":"Eating"}'

# y = json.loads(x)
# print(y["nick_name"])
# print(y)

# last_name=(list1[4])
# first_name= (list1[0])
# nick_name=(list1[1])
# Hobby1= (list1[3])
# Hobby2=(list1[2])
# Food1=(list1[5])
# Food2= (list1[6])
# Food3= (list1[7])
# Location1= (list1[8])
# Location2= (list1[9])
# Location3= (list1[10])


# print(f'My name is ({last_name} {first_name })')
# print(f'Some people call me ({nick_name})')
# print(f'I like the name ({nick_name}) ')
# print(f'I like playing({Hobby1}), I still like ({Hobby2})')
# print(f'Some of my favorite ({Food2}) include: ({Food1} {Food2} and {Food3} {Food2})')
# print(f'I stay in ({Location1}), schooled in ({Location3}) and currently in ({Location2})')


# score = 70
# if score >= 70 and score <= 100:
#     print("You got an A")
# else:
#     print("")
    
# if score >= 60 and score <= 69:
#     print("You got a B")
# else:
#     print("")
    
# if score >= 50 and score <= 59:
#     print("You got a C")
# else:
#     print("")
    
# if score >= 45 and score <= 49:
#     print("You got a D")
# else:
#     print("")

# if score >= 40 and score <= 44:
#     print("You got a E")
# else:
#     print("")
    
# if score >= 0 and score <= 39:
#     print("You got an F")
# else:
#     print("")

# if score >= 40 and score <= 100:
#     print("You passed")
# else:
#     print("You failed")

# import json

# x = {
#   "name": "Eric",
#   "age": 21,
#   "married": False,
#   "divorced": False,
#   "children": None,
#   "pets": "Dog",
#   "cars": [
#     {"model": "BMW 230", "mpg": 27.5},
#     {"model": "Ford Edge", "mpg": 24.1}
#   ]
# }

# print(json.dumps(x,indent=3, separators=(". ", "= "), sort_keys=True))

# cars = ["ford", "volvo", "bmw"]

# # x = len(cars)
# # for x in cars:  
# #     print(x)
# cars.append("lexus")
# print(cars)

# txt = "The best things in life are free!"
# if "free" in txt:
#   print("Yes, 'free' is present.")
# else:
#     print("No, 'free' is not present")

# a = "Hello, world"
# x = (a.replace('H', 'B'))
# print(x)

# x = 1
# a = float(x)
# b = str(a)

# print(a)
# print(type(a))


# print("/nMultiplication Table/n") 

# for numbers in range(1, 13):
#     for multiplier in range(1, 13):
        
#         print(f'{numbers} x {multiplier} = {numbers * multiplier}')

import csv
import os



filename = str(input("Enter the name of the csv file: "))

if os.path.exists(filename):
    print("File existing")
else:
    print("File does not exit. Creating file")
    with open(filename, mode = 'w', newline = '') as file:
        writer = csv.writer(file)                              # Creates the file
        
        writer.writerow(["Name", "Age", "Gender"])             # Header row

count = 1

while count <4:

    print("Enter credentials")
    
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    gender = input("Enter your gender: ")

    with open(filename, mode = 'a', newline = '') as file:
        writer = csv.writer(file)
        writer.writerow ([name, age, gender]) 
    
    count += 1
    
print("Information successfully written to the csv file")  
