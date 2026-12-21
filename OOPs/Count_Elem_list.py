class Count_Elem:
    def __init__(self,target,l):
        self.count=0
        self.target=target
        self.l=l
        for i in self.l:
            if(i==self.target):
                self.count+=1
        
    def count_print(self):
        print(self.count)

l=[int(x) for x in input().split()]
target=int(input("enter the number you want to count occurrences for: "))
cal=Count_Elem(target,l)
cal.count_print()
