def inverted_triangle(n):
    for i in range(n,0,-1):
        for j in range(0,i):
            print("*",end="")
        print("")    
num=int(input("enter the height of triangle: "))        
inverted_triangle(num)
