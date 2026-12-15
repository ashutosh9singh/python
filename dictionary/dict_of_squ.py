def dict_squ(n):
    squares={}
    for i in range(1,n+1):
        squares[i]=i*i
    return squares     

num=int(input("enter the range: "))
squ_dict=dict_squ(num)
print(squ_dict)
