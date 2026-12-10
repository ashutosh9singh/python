#arithmetic_product function
def cumulative_sum(n):
    prev_no=0
    print(f"\nPrinting current and previous number sum in a range{n}")
    for i in range(n):
        print(f"Current Number {i} Previous Number {prev_no} Sum: {prev_no+i}")
        prev_no=i
    
#taking input 
n=int(input("enter the range: "))
#calling function
result=cumulative_sum(n)
