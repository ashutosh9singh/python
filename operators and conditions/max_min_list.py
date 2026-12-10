def max_min_list(l):
    if not l:
        return None, None

    max_l=l[0]
    min_l=l[0]
    for i in l:
        if i>max_l:
            max_l=i
        elif i<min_l:
            min_l=i
            
    return (min_l,max_l)
    
#taking input 
l=[int(x) for x in input("Enter the elements with space: ").split()]

#calling function
min_l,max_l=max_min_list(l)
print(f"Largest:{max_l} Smallest: {min_l}")
