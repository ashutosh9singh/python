#arithmetic_product function
def variable_swapping(n1, n2):
    print(f"before Swap: a = {n1}, b = {n2}")
    n1,n2=n2,n1
    print(f"after Swap: a = {n1}, b = {n2}")
    
#taking string input 
n1=int(input("enter the 1st number: "))
n2=int(input("enter the 1st number: "))
#calling function
variable_swapping(n1, n2)
