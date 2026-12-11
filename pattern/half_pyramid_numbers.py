def half_pyramid_numbers(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(i, end=" ")
        print()         

n=int(input("enter height of triangle: "))
half_pyramid_numbers(n)
