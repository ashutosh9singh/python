def substring_frequency(l,target):
    freq=0
    for i in l:
        if(i==target):
            freq+=1
    return freq
    
l=input("enter items seprate by space: ").split()
target=input("enter the word to find its frequency: ")
res_freq=substring_frequency(l,target)
print(res_freq)
