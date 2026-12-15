def capitalize_string(lst):
    new_str=""
    for word in lst:
        word=word.capitalize()
        new_str=new_str+word+" "
    
    return new_str      
    

strr=input("enter a sentence: ").split()
updated_str=capitalize_string(strr)
print(updated_str)
