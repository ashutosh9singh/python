def letter_count(l1):
    for i in l1:
        count=0
        for j in i:
            count+=1
        print(f"{i}-{count}",end=" ")
    
l1=input("Enter words separated by space: ").split()
letter_count(l1)
