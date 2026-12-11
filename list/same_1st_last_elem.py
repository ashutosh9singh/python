def same_1st_last_elem(l):
    if(l[0]==l[-1]):
        return True
    else:
        return False

l=input("enter items seprate by space: ").split()
result=same_1st_last_elem(l)
print(result)
