# var1= "obi"
# print(type(var1))

# var1= 25.5
#print(type(var1))  #print(type(var1)) is used to check the data type of the variable var1. In this case, it will print <class 'float'> because var1 is assigned a floating-point number (25.5).

#var1= "A"   #var is a container that holds a value. It is like a box that can store different types of data, such as numbers, text, or even more complex data structures. In this case, var1 is a variable that holds the string "A". The type of var1 is str, which stands for string, because it contains a sequence of characters.
# var2= "a"
# print(ord(var1)) 
# print(ord(var2))

# x= int(var1)
# print(x)
# print(type(x)) 

# x=y=z= "orange"
# print(x)
# print(y)
# print(z)

# x=y=z="orange" #assigning the same value to multiple variables
# print(x)
# print(y)
# print(z)

# x,y,z= "orange", "banana", "cherry" #assigning multiple values to multiple variables
# print(x)
# print(y)
# print(z)

#var1= "Eric"  #for loop: you can use any letter when dealing with loop
# for z in var1: 
#     print(z)

#print(len(var1))

# var2= "  Obi is a boy    " #len() is a built-in function that counts the number of items in an object. When the object is a string, it counts the number of characters in the string, including spaces.
# print(len(var2))
# print("boy" in var2) #The "in" keyword is used to check if a specific value exists within a sequence (like a string, list, or tuple). In this case, it checks
# print(var2[1:8:2]) #This is called slicing. It allows you to extract a portion of a string by specifying the starting and ending indices. In this case, it will extract the characters from index 1 to index 5 (the character at index 6 is not included) from the string var2, which is "Obi is a
# var3="informationtechnology"
#print(var3[1:8:2]) #This will print the characters from index 1 to index 7 (the character at index 8 is not included) from the string var3, which is "information".
# print(var3[1::3]) #This will print the characters from index 1 to index 7 (the character at index 8 is not included) from the string var3, which is "information". The step of 2 means it will print every second character in that range. So it will print "nfrto".



# my_list1 = ["orange", "apple" ,"mango", "banana", "grape", "orange", "cucumber", "papaya", "watermelon"]
# my_list2 = ["cow", "cat"]

# numbers = [i for i in range(51) if i % 5==0] 
# print(numbers)

# my_list1.append
# print(my_list1)
# my_list3 = [my_list1[fruit_items] for fruit_items in range(len(my_list1)) if fruit_items % 2 == 1]
# print(my_list3)

# print(my_list2 + my_list1)
# # print(my_list[4])

# fruit1 = my_list[4]

# print(fruit1[0].upper()) #This will print the first character of the string stored in fruit1, which is "g" from "grape", and convert it to uppercase, resulting in "G".
# print(fruit1[0].lower()) #This will print the first character of the string stored in fruit1, which is "g" from "grape", and convert it to lowercase, resulting in "g". Since "g" is already in lowercase, the output will be "g".
# print(var2.strip()) #The strip() method is used to remove any leading and trailing whitespace characters from a string. In this case, it will remove any spaces at the beginning and end of the string var2, which is "O bi is a b oy". The result will be "O bi is a b oy" without any extra spaces at the start or end.
# var1= "Obi is a boy"
# var2= "Ada is a girl"
# print(var1 +" "+ var2) #The + operator is used to concatenate (combine) two strings. In this case, it will combine the string var

# tuple_1 = ("orange", "apple" ,"mango", "banana", "grape", "orange", "cucumber", "papaya", "watermelon")

# print(type(tuple_1))
# print(len(tuple_1))
# print(tuple_1[6])

# x = list(tuple_1) #how to update a tuple
# x.append("egg")
# tuple_1 = tuple(x)
# print(tuple_1)


# set_1 = {"orange", "apple" ,"mango", "banana", "grape", "orange", "orange", "papaya", "mango", "apple"}
# # set_1.add("cucumber")
# for fruits in set_1:
#     print(set_1)

# dict_1 = { "name" : "eric", "other_name" : "chinedu", "age" : 21 }
# print(dict_1)

a = 35
b =50 
if a>b:
    print("a is greater") 
else:
    print("b is greater")