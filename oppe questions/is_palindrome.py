def is_palindrome(s: str) -> bool:
    cleared=""
    for i in s.lower():
        if ('a' <= i <= 'z') or ('0'<=i<='9'):
            cleared+=i
    return cleared==cleared[::-1]
