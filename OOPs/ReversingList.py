class ReversingList:
    def __init__(self,l):
        self.l=l
        
    def reverse_list(self):
        newlist=[]
        for i in range(len(self.l)-1,-1,-1):
            newlist.append(self.l[i])      
        return newlist    

l=[int(x) for x in input().split()]
rev=ReversingList(l)
newlist=rev.reverse_list()
print(newlist)
