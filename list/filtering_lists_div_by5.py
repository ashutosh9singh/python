def filtering_lists_div_by5(l):
    updated_list=[]
    for i in range(len(l)):
        if(l[i]%5==0):
            updated_list.append(l[i])
        
    return updated_list
    
l=[int(x) for x in input("enter items seprate by space: ").split()]
res_list=filtering_lists_div_by5(l)
print(res_list)
