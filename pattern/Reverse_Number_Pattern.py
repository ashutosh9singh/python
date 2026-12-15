def reverse_number_pattern(n):
    temp=n
    for j in range(1,n+1):
        for i in range(temp-j+1,0,-1):
            print(i,end="")
        print()    
    return

num=int(input("enter the triangle height: "))
reverse_number_pattern(num)
