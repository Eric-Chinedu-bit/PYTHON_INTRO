import pandas as pd
import numpy as np

# data = [1, 2, 5, np.nan, 6, 7, 8]

# s = pd.Series(data)

# print(s.fillna(7000))
# print(s.dropna())


# raw = ["eric", "ada", "obi", 'chioma']

# y = pd.Series(raw, index = ['a', 'b', 'c', 'd'])
# print(y['c']) 

# s1 = pd.Series([1, 2, 3], index = ['a', 'b', 'c'])
# s2 = pd.Series([4, 5, 6], index = ['a', 'b', 'c'])

# print(s1 + s2)

# Working with DataFrames

data = {
    'Name' : ['John', 'Anna', 'Peter'], 
    'Age' : [28, 24, 35], 
    'Occupation' : ['Engineer', 'Artist', 'Writer']
}

df = pd.DataFrame(data)

print(dir(df))