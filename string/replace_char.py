def replace_char(strr,to,frm):
    a=strr.replace(to,frm)
    return a


strr=input("enter the string to edit: ")

replaced=input("enter what you want to replace: ")
replace=input("enter what you want to replace it with: ")

updated_str=replace_char(strr,replaced,replace)
print(updated_str)
