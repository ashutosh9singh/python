def absolute_time_diffrence(time1, time2):
    h1,m1=map(int, time1.split(":"))
    h2,m2=map(int, time2.split(":"))
    
    total_minutes1=(h1*60)+m1
    total_minutes2=(h2*60)+m2
    
    diff=abs(total_minutes1-total_minutes2)
    hours, minutes = divmod(diff, 60)
    
    ''' Doing the exact same thing manually:
        hours = 465 // 60   # 7
        minutes = 465 % 60  # 45'''
        
    return f"{hours:02d}:{minutes:02d}"    
