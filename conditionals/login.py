"""
1. create two variables: user name and password

"""

# user_name = (input("Enter User Name: "))
# Password = (input("Enter Password: "))

 
# if user_name != "ChineduEric" and Password != "12345678":
#     print("Wrong Credentials!!!\nTry again")
    
# elif user_name != "ChineduEric" and Password == "12345678":
#     print("Wrong User name\nTry another User name")    
    
# elif user_name == "ChineduEric" and Password != "12345678":
#     print("Wrong Password,\nTry again")
    
# elif user_name == "ChineduEric" and Password == "12345678":
#     print("Bad guy, you fit enter")
    
# else:
#     print("Input Credentials!!! ")

###OR

users ={
    "obi" : "1111",
    "ada" : "2222",
    "eric" : "3333",
    "hmmm" : "4444"
}

username = input("Enter username: ")
password = input("Enter password: ")

for key,value in users.items():
    if username == key and password == value:
        print("Login Successful")
        break
else:
    print("Invalid Username and Password.")    
