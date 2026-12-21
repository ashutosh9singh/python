class Cube_cal:
    def __init__(self,limit):
        self.limit=limit
        
    def show_cube(self):
        for i in range(1,self.limit+1):
            cube=i**3
            print(f"Current Number is : {i}  and the cube is {cube}")

cal=Cube_cal(3)
cal.show_cube()
