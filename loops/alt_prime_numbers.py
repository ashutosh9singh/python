def alt_prime_numbers(n):
    prm=[]
    for i in range(2,n+1):
        count=0
        for j in range(2,i):
            if i%j==0:
                count+=1
                break
        if count==0:
            prm.append(i)
    prm=prm[0::2]
    return prm
    
num=int(input("enter the limit: "))
prm_lst=alt_prime_numbers(num)
print(prm_lst)
