def mul_table(n):
    for i in range(1,11):
        mul=i*n
        print(f"{n}x{i}={mul}")
    return    
    
n=int(input("enter the number to print multiplication table: "))
mul_table(n)
