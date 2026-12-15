def digit_in_string(strr):
    num="1234567890"
    for text in strr:
        for j in num:
            if j in text:
                print(f"the {text} word contains a numbers in the sentence")
                break
    return             
    

strr=input("enter a sentence: ").split()
digit_in_string(strr)
