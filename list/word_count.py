def word_count(l1):
    frequency={}
    for i in l1:
        if i in frequency:
            frequency[i]+=1
        else:
            frequency[i]=1
    return frequency        
    
l1=input("Enter words separated by space: ").split()
a=word_count(l1)
print(a)
