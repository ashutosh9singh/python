class Print_Odd_Elem:
    def __init__(self,l):
        self.l=l
        
    def print_elem(self):
        for i in range(1,len(self.l),2):
            print(self.l[i])            

l=[int(x) for x in input().split()]
cal=Print_Odd_Elem(l)
cal.print_elem()
