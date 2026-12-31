n=int(input())
names=[]
for i in range(n):
    names.append(input().strip())

formatted_names=[]
for i in names:
    split_name=i.split()
    size=len(split_name)

    f=""
    for j in range(size-1):
        f+=split_name[j][0]+"."

    name=split_name[size-1]+", "+f
    formatted_names.append(name)

formatted_names.sort()
for i in formatted_names:
    print(i)
