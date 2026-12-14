def leap_year_check(n):
    if(n%4==0 and n%100!=0) or (n%400==0):
        print("leap year")
    else:
        print("not a leap year")
num=int(input("enter the year to check: "))
leap_year_check(num)
