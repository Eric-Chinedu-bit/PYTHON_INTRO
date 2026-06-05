import time

list1 = []
list2 = []

def get_list(list_name):
    item = []
    
    while True:
        value = input(f'Enter a value for {list_name}')
        item.append(value)
        
        done = input("Are you through? (yes/no): ") .strip().lower()
        if done =="yes":
            break 
        
    return item

print("Enter value for list 1")
list1 = get_list ("list 1")

print("\nEnter values for List 2")
list2 = get_list("List 2")

if len(list1) != len(list2):
    print("\nLenght of lists don't match")
    exit()
    
print("\nlengths mathch. Proceeding")

for _ in range(3):
    print(".")
    time.sleep(1)
    
result_dict = dict(zip(list1, list2))
print("\nFinal Dictionary:")
print(result_dict)