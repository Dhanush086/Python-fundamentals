def check_palindrome(text):
    if text==text[::-1]:
        return "palindrome"
    else:
        return "Not a palindrome"
word=input("Enter a word: ")
result=check_palindrome(word)
print(result)