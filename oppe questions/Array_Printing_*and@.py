n,t = map(int, input().split())
matrix=[]

for i in range(n):
    l=input().split()
    matrix.append(l)

for i in range(n):
    for j in range(n):
        if int(matrix[i][j])>=t:
            if(j<n-1):
                matrix[i][j]="@ "
            else:
                matrix[i][j]="@"
        else:
            if(j<n-1):
                matrix[i][j]="* "
            else:
                matrix[i][j]="*"

for i in range(n):
    for j in range(n):
        print(matrix[i][j],end="")
    print()
