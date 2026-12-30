def is_multiple(a: int, b: int) -> bool:
    if(a%b==0):
        return True
    elif(b%a==0):
        return True
    else:
        return False
