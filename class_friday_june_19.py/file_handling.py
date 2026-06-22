import os
import csv

# working_directory = os.getcwd()         #to get working directory
# print(f'I am currently on this folder: {working_directory}')

## to create new directory
# new_directory = 'new_dir2'            
# os.markeddirs(new_directory)
# print(f'The directory {new_directory} has been created successfuly.\nThank you')


## Listing the content of a directory
# dcontent = os.listdir(working_directory)   
# print(dcontent)


# # Changing the current working directory is done using chdir() method
# new_directory = r"C:\Users\HomePC\Desktop\file handling"
# os.chdir(new_directory)
# print(f'The working directory has been changed successfully')

# dcontent = os.listdir(new_directory)   
# print(dcontent)


## Working with files on python
# file_object = opem(filename, mode, encoding)

# file = open("data.txt", "w")

# with open("data6.txt", "w") as file:
#     file.write("      This is line 1 \n")
#     file.write(" This is the line dog   \n")
#     file.write("This is the line ciw \n")
#     file.write("This is the line r   \n")
#     file.write("   This is the line avfvjf \n")
#     file.write("This is the line hiflkvfvdfov  \n")
#     file.write("This is the line vfjvskjv   \n")
#     file.write("      This is the line 2\n")

    
#     lines = ['line 1\n', 'line 2\n', 'line 3\n']
#     file.writelines(lines)
    
# Reading files

# with open('data6.txt', 'r') as file:
#     content = file.readlines() 
#     print(content[1])

# with open('data6.txt', 'r') as file:
#     for line in file:
#         print(line)

# Working with csv
'''
Name,Age,City,Score
Alice,25,Lagos,85
bob,30,Abuja,92
Carol,22,Port Harcourt,78
'''

data = [
    ["user_id", "Name", "Age", "City"],
    [1, "Alice Johnson", 28, "Lagos"],
    [2, "Bob Smith", 35, "Abuja"],
    [3, "Charlie Brown", 42, "Port Harcourt"]  
]

with open("class10.csv", "w", newline="") as file :
    writer = csv.writer(file)
    writer.writerows(data)
    
print("CSV file created successfully")


# Reading csv file
with open("class10.csv", "r") as file:
    reader = csv.reader(file)
    
    # First row is usually headers
    headers = next(reader)
    print(f'Columns : {headers}')
    
    # Process data rows
    for row in reader:
        user_id = row[0]
        name = row[1]
        age = row[2]
        city = row[3]
        
        print(f'User {user_id}: {name}, {age} years old, from {city}')
