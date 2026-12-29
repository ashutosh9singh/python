with open(filename,"r") as f:
    z=int(f.readline().strip())

    char=[]
    for line in f:
        char.append(line.rstrip("\n"))

    i=0
    while i<len(char):
        for spaces in range(z):
            if i<len(char):
                print(" "*spaces+char[i])
                i=i+1

        for spaces in range(z-2,0,-1):
            if i<len(char):
                print(" "*spaces+char[i])
                i=i+1
