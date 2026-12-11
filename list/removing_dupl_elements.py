def removing_dupl_elem(l):
    new_list=list(set(l))
    return new_list

l=[int(x) for x in input("enter items seprate by space: ").split()]
updated_list=removing_dupl_elem(l)
print(updated_list)
