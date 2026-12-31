def extract_middle_elements(lst:list):
    list_length=len(lst)
    if(list_length==2 or list_length==1):
        return lst
    middle_index=list_length//2
    middle_elem=[]
    if list_length%2==0:
        middle_elem.append(lst[middle_index-1])
        middle_elem.append(lst[middle_index])
    else:
        middle_elem.append(lst[middle_index])

    return middle_elem
