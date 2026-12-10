def list_manipulation(l):
    new_item=input("enter new item: ")
    l.append(new_item)
    l.pop(1)
    return l
    
#taking input 
l=input("enter the items seprated by space: ").split()

#calling function
updated_list=list_manipulation(l)
print(updated_list)
