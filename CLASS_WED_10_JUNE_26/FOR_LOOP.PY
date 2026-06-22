# FOR <VARIABLE> IN <COLLECTION>
        #This block runs for each item  in the collection
        #<variable> holds the current item on each iteration
        
# This is the list list in  the loop example

# scores = [70, 30, 50, 45, 60]

# for score in scores:
#     print(f'This is your score: {score + 2}')
    

##### Classwork
# names = ["Eric", "Ada", "Obi"]

# for name in names:
#     print(f'Good morning, {name}. How was your night.')


# # Using for loop on dictionary
# db_config = {
#         "host" : "db.techrise.ng",
#         "port" : 5432,
#         "name" : "analytics_db",
#         "max_connection" : 50           
# }

# for key in db_config:
#         print(key)
        
#iterating over dictionary values
# for value in db_config.values():
#         print(value)
        
#looping over a key and value pair
# for key, value in db_config.items():
#         print(f'{key}: {value}')
    

# db_config = {
#         "host" : ["db.techrise.ng", "Red"],
#         "port" : [5432, 564],
#         "name" : ["analytics_db", "Simple"],
#         "max_connection" : [50, 40]           
# }

# for key, values in db_config.items():
#     print(values)
#     # for value in values:
#     #     print (value)


name = 'obi'  
def greet():
        name = 'ada'
        print(name)
       
print(name) 
greet()