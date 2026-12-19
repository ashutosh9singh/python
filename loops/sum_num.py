def sum_num(n):
    summ=0
    for i in range(1,n+1):
        summ+=i
    return summ 
    
n=int(input("enter limit to print sum of n numbers: "))
summ=sum_num(n)
print(f"the sum is {summ}")
