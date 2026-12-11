def multiplication_table_grid(n):
    for i in range(1,n+1):
        for j in range(1,11):
            print(i*j,end="\t")
        print()    
    return    
n=int(input("enter the range for mul_table grid: "))
multiplication_table_grid(n)
