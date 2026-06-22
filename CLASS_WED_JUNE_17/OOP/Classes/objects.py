# class Myclass:
#     x = 5
#     y = 10
#     z = 50
# class1 = Myclass()
# class2 = Myclass()

# print(type(class1))

# # print(class1.x)
# # print(class1.y)
# # print(class1.z)

# print(class1 is class2) 

# class Dog():
#     def __init__(self, name, breed, color, purpose, gender):
#         self.name = name
#         self.breed = breed
#         self.color = color
#         self.purpose = purpose
#         self.gender = gender
#     # name = ""      
#     # breed = ""
#     # color = ""
#     # purpose = ""
#     # gender = ""
   
# #     def speak(self):
# #         print(" Woof Woof")
        
# dog1 = Dog("Derek", "german sh", "black", "security", "male")
# # # print(dog1.purpose)

# # class Book():
# #     def __init__(self,title, author, publisher, date_created, price):
# #         self.title = title
# #         self.author = author
# #         self.publisher = publisher
# #         self.date_created = date_created
# #         self.price = price
        

# # book1 =  Book("HIM", "Eric", "Chinedu", "2004-3-3", "$3,000,000")
# # book2 =  Book("Which Way", "Eric", "Chinedu", "2005-3-3", "$10,000,000")
# # book3 =  Book("The Way", "Eric", "Chinedu", "2006-6-12", "$11,000,000")

# # print(book2.title)

# # class User():
# #     def __init__(self, username, password):
# #         self.username = username
# #         self.__password = password
# #     def get__password(self):
# #         return self.__password
    
# # user1 = User('coded', '1234')
# # user2 = User('decoded', '5678') 

# # print(user1.get__password())

# class Animals():
#     def __init__(self, name, breed, color, animal_type):
#         self.name = name
#         self.breed = breed
#         self.color = color
#         self.animal_type = animal_type
        
#     def get_details(self):
#         return f'Name: {self.animal_type}\nBreed: {self.breed}\nName: {self.name}\nColor: {self.color}'

# class Dog(Animals):
#     def speak(self):
#         return "Woof Woof"
# class Lion(Animals):
#     def speak(self):
#         return "Roaring"
# class Cat(Animals):
#     def speak(self):
#         return "meow meow"
# class Goat(Animals):
#     def speak(self):
#         return "mehnnn mehnnn"

# dog3 = Dog('rex', 'VDD(Very Dark Dog)', 'black', 'dog')
# cat = Cat('rex', 'VDD(Very Dark Dog)', 'black', 'dog')
# lion = Lion('rex', 'VDD(Very Dark Dog)', 'black', 'dog')
# goat = Goat('rex', 'VDD(Very Dark Dog)', 'black', 'dog')
# print(dog3.speak(), cat.speak(), lion.speak(), goat.speak())
# # print(cat.speak())
# # print(lion.speak())
# # print(goat.speak())

# for animal in [dog3, cat, lion, goat]:
#     print(animal.speak())
    
