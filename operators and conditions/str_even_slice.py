#arithmetic_product function
def str_even_slice(strr):
    for i in range(len(strr)):
        if (i%2==0):
            print(strr[i])
    
#taking string input 
strr=input("enter the string: ")
#calling function
str_even_slice(strr)
