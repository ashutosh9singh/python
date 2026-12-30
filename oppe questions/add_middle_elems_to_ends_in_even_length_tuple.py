def add_middle_elems_to_ends_in_even_length_tuple(t:tuple)->tuple:
    if(len(t)==2):
        return t
    middle=(len(t))//2
    new_tup=()
    new_tup+=(t[middle-1],)
    for i in range(middle-1):
        new_tup+=(t[i],)

    for i in range(middle+1,len(t)):
        new_tup+=(t[i],)
    new_tup+=(t[middle],)

    return new_tup
