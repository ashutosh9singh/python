def common_elem(l1,l2):
    set_1=set(l1)
    set_2=set(l2)
    comman= set_1 & set_2
    return comman
    
l1=[int(x) for x in input("Enter first list numbers: ").split()]
l2=[int(x) for x in input("Enter second list numbers: ").split()]
comman=common_elem(l1,l2)
print(comman)
