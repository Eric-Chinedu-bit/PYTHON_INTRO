while True:
    password1 = str(input("Enter password (Atleast 8 characters): "))
    password2 = str(input("Enter password again (Atleast 8 characters): "))
   
    if len(password1) <8 or len(password2)< 8 :
        print("\nPassword should be atleast 8 characters!!!")
    elif len(password1) != len(password2):
        print("\nPassword does not match!!!")
    elif password1 != password2 :
        print("Password does not match!!!")
    else:
        print("Password successfully created✅")
        break