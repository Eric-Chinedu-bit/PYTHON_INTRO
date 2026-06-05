#Palindrome_checker

My_list = ['mummy', 'hannah', 'murder for a jar of red rum', 'mom', 'seagull', 'tomato', 'no lemon', 'no melon', 'some men interpret nine memos', 'madam']

palindromes= [word
              for word in My_list
              if word == word [::-1]
              ]

print(palindromes) 