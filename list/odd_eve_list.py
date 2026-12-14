def odd_eve_list(l1):
    odd_lst=[]
    eve_lst=[]
    for i in l1:
        if i%2==0:
            eve_lst.append(i)
        else:
            odd_lst.append(i)
    return odd_lst,eve_lst     
    
l1=[int(x) for x in input("Enter first list numbers: ").split()]
a,b=odd_eve_list(l1)
print(f"odd list:{a}")
print(f"even list:{b}")
