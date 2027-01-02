balls=0
runs=0
prev_bat=None

while True:
    bat, bowl=map(int, input().split())
    balls+=1
    if bat == bowl or bat == prev_bat:
        break
    if bat == 0:
        runs+=bowl
    else:
        runs+=bat
    prev_bat=bat
print(balls, runs)
