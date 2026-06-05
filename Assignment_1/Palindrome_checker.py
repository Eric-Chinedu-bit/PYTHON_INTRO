#Palindrome_checker

My_list = ['mummy', 'hannah', 'murder for a jar of red rum', 'mom', 'seagull', 'tomato', 'no lemon, no melon', 'some men interpret nine memos', 'madam']

def is_palindrome(text):
    cleaned_text = " ".join (word for word in text if word .isalnum())
    return cleaned_text ==cleaned_text[::-1]

for word in My_list:
    if is_palindrome(word):
        print (f'{word} is palindrome')
    else:
        print(f'{word} is not a palindrome')
              
