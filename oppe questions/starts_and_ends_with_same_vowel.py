def starts_and_ends_with_same_vowel(s: str) -> bool:
    s=s.lower()
    if len(s)==0:
        return False
    vowel="aeiou"
    st_letter=s[0]
    for i in vowel:
        if st_letter==i:
            break
    else:
        return False
    if(s[0]==s[-1]):
        return True
    else:
        return False
