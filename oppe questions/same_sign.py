def same_sign(a, b):
    if a==0 and b==0:
        return True

    if a==0 and (b>0 or b<0):
        return False
    if b==0 and (a>0 or a<0):
        return False

    if a>0:
        a=1
    else:
        a=0
    if b>0:
        b=1
    else:
        b=0

    if a==b:
        return True
    else:
        return False
