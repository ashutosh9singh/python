# This writes the stdin to the input file
import tempfile
import sys
_, filename = tempfile.mkstemp(prefix="case")
with open(filename, 'w') as f:
    f.write(sys.stdin.read())
    #..........................................

with open(filename,"r") as f:
    line=f.readline()
    while line !="":
        lst=line.split(",")
        word=lst[0]
        new_word=""
        for i in range(1,len(lst)):
            idx=int(lst[i])-1
            new_word+=word[idx]
        line=f.readline()
        print(new_word)
