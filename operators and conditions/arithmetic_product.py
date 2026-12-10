#arithmetic_product function
def arithmetic_product(num1, num2):
    if num1*num2<=1000:
        return num1*num2
    else:
        return num1+num2
        
#taking input 
num1=int(input("enter 1st number: "))
num2=int(input("enter 1st number: "))

result =arithmetic_product(num1, num2)
print("the result is:",result)
