def timer(sec):
    import time
    while(sec>0):
        print(sec)
        
        # Pause the program for 1 second
        time.sleep(1)
        #updation to stop
        sec-=1
    

sec=int(input("enter time for countdown in sec: "))
updated_str=timer(sec)
