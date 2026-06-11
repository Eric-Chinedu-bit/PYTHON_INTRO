name = input("Enter Your Name: ").title().strip()


# if name == "Harry":
#     print("Gryffindor")
# elif name == "Ron":
#     print("Gryffindor")
# elif name == "Hermione":
#     print("Gryffindor")
# elif name == "Draco":
#     print("Slytherin")
# else:
#     print("Who goes you?")

###OR
    
# match name:
#     case "Harry":
#         print("Gryffindor")
#     case "Ron":
#         print("Gryffindor")
#     case "hermione" :
#         print("Gryffindor")
#     case "Draco": 
#         print("Slytherin")
#     case _:
#         print("who goes you?")
        
###OR
match name:
    case "Harry" | "Ron" | "Draco" :
        print("Gryffindor")
    case "Draco": 
        print("Slytherin")
    case _:
        print("who goes you?")