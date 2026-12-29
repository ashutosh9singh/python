def is_reverse_combined_palindrome(s1: str, s2: str) -> str:
    org_word=s1+s2
    s1_rev=s1[::-1]
    rev_str=s1_rev+s2
    if rev_str == rev_str[::-1]:
        return True
    else:
        return False
