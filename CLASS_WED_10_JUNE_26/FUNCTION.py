"""
Functions

The anatomy of a python function

def        → Keyword telling python you're defining a function
name       → Meaning identifier (use snake_case: get_user_by_id)
parameters → Inputs the function needs (in parentheses)
body       → The indented block of code that runs when called
return     → sends a result back to whoever called the function
 """
 
 
# def greet_user(name):            # 'name' is the PARAMETER
    #  message = f'Welcome to the platform, {name}!'  
    #  return message              #Return the result 
 
 
## CALLING the function - provide an ARGUMENT
# result = greet_user('Ada')          #"Ada" is the ARGUMENT
# print(result)                       # Welcome to the platform, Ada!

# Call it with different arguments- Same logic, different data
# print(greet_user("Kemi"))
# print(greet_user("Tunde"))


def greet_user(name):            # 'name' is the PARAMETER
     message = f'Welcome to the platform, {name}!'  
     return message    
result = greet_user('Ada')
print(result)