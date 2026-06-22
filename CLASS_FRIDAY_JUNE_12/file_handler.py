def addition(*args):
    result = sum(args)
    return result
    
# print(addition(5, 9, 9, 100, 30493, 8))


def greetings(*names):
    for name in names:
        print(f'good morning {name}')
    
# greetings("Eric", "Obi")
        
def build_profile(**profiles):
    profile = {}
    for key, value in profiles.items():
        profile[key] = value
    return profile
    
# user = build_profile(name = "Eric", age = 21, city = "lagos", role = "Snr dev")

# print(user)

def name_age(**profiles):
    """ A dict ccontaining name and age"""
    data_base = {}
    
    for key, value in profiles.items():
        data_base[key] = value
    return data_base

persona = name_age(name = "Eric", age = 21)

# print(persona)

# print(name_age.__doc__)
    