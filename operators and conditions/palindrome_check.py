def palindrome_check(n):
    temp=(n)
    if(temp==temp[::-1]):
        return f"{temp} is palindrome"
    else:
        return f"{temp} is not a palindrome"

n=input("enter the number or word to check palindrome: ")
print(palindrome_check(n))
