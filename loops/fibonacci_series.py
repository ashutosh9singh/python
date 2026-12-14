def fibonacci_series(n):
    a,b=0,1
    for i in range(1,n+1):
        print(a,end=" ")
        res=a+b
        a=b
        b=res
num=int(input("enter the number: "))
fibonacci_series(num)
