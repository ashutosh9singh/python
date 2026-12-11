def merging_lists(l1,l2):
    new_list=[]
    for i in l1:
        new_list.append(i)
    for i in l2:
        new_list.append(i)
    return new_list
    
l1=input("enter elements with space: ").split()
l2=input("enter elements with space: ").split()
updated_list=merging_lists(l1,l2)
print(updated_list)
