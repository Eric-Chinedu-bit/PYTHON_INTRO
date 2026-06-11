# Working with While Loops

# While  <conditions>
    # This block runs repeatedly as long as conditions is True
    # CRITICAL: Something in this block must eventually make
    # The conditon false, or the loop will run forever!
    
# count = 0
# while count <= 4:
#     print("we have eaten breakfast.")
#     count +=1


## Example of the use of while-loop
# command = " "

# while command != "exit":
#     command = input("Write a command: ")
    
##Class work
## Using while loop to create a 
# count = 1
# ages = []

# while count <=5:
#     user_age = input("How old are you?: ").strip()
#     if user_age.isdigit():
#         ages.append(user_age)
#         count +=1
#     else:
#         print('Write your age in figure')
# print(ages)
# for age in ages:
#     print(f'I am {age} years old.')
    
# print(ages)


## Using break
# count = 1
# ages = []

# while count <=5:
#     user_age = input("How old are you?: ").strip()
#     if user_age.isdigit():
#         ages.append(user_age)
#         count +=1
#     else:
#         print('Write your age in figure')
#     break
# print(ages)
# for age in ages:
#     print(f'I am {age} years old.')

## Example
# --- Break: Stops as soon as a problem is found ---

# pipeline_stages = ['extract', 'transform', 'validate', 'load']
# failed_stage = 'validate'

# for stage in pipeline_stages:
#     print(f'Running stage: {stage}')
#     if stage == failed_stage:
#         print(f"FAILURE at '{stage}'. Stopping pipeline")
#         break
    
# #--- CONTINUE: skip null/missing records---
# records = [
#     {'id': 1, 'value': 500},
#     None, 
#     {'id': 3, 'value': 750}, 
#     None,
#     {'id': 5, 'value': 300}
# ]

# total = 0
# for record in records:
#     if record is None:
#         print ("skipping null record...")
#         continue 
#     total += record["value"]
 
# print(f"Total value of valid records: {total}")  

### Classwork 
"""
Build a mini pipeline simulator
    create a list of 8 records. make 2 of them None (simulate corrupt sata).
    use for loop with continue to skip None records and print a skip message .
    for each valid record (a dictionary), print it's values. 
    """
    
record2 = [
    {'id': 1, 'value': 500},
    None, 
    {'id': 3, 'value': 750}, 
    None,
    {'id': 5, 'value': 300},
    {'id': 7, 'value': 1000},
    {"id": 9, 'value': 3000}
]

for record in record2:
    if record is None:
        print ("skipping null record...")
    else: 
        print(f"{record['value']}") 