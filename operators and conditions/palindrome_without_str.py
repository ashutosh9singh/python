def palindrome_without_str(n):
    if(n==0):
        return 0
    temp=0
    while n>0:
        temp=(temp+n%10)*10
        n=n//10
    return temp//10   

num=abs(int(input("enter the number: ")))
a=palindrome_without_str(num)
if (a==num):
    print("palindrome")
else:
    print("not palindrome")
