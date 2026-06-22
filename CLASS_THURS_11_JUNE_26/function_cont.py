# x = # # # # # # # 
      # # # # # #
      # # # # #
      # # # #
      # # #
      # #
      #
def reverse_hashtag_step():
    for i in range(10):
        for d in range(9 - i):
                print("# ", end = "  "  ) 
        print(" ")  
   
    
# x = # # # # 
      # # # #
      # # # #
      # # # #
def hashtag_cube():
    for i in range(4):
        for d in range(4):
                print("# ", end = "  "  ) 
        print(" ")


# x = #
      # #
      # # #
      # # # #
      # # # # #
def hashtag_step():     
    for i in range(8):
        for d in range( 1+ i):
            print("#", end = "  " )
        print() 
        

# def show():
#     first_name = "Eric"
#     last_name = "Chinedu"
#     message = f"Come here now, {first_name} {last_name}"
#     return  message
# result = show()
    
    
    
# def  fahrenheit_to_celsius(fahrenheit):
#     return (fahrenheit - 32) * 5 / 9

# print(fahrenheit_to_celsius(10))

    
# def add(a,b):
#     return a + b

# result = add(30)
# print(result)

# new = result * 9
# print(new)
    
# def Greeting(name = "Eric", gender = "male", age = 25) :
#     print(f"My name is {name}, I am {age} years old and a {gender} ")

# Greeting()

fruits = ["orange", "apple", "banana"]
my_car = ["bmw", "benz", "toyota"]

def print_fruits(fruits):
    for fruit in fruits:
        print(fruit)

print_fruits(my_car +  fruits)