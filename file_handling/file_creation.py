def file_creation(n):
    with open("notes.txt", "w") as file:
        for i in range(1,n+1):
            file.write(input("enter text to save: ")+"\n")
    return 

def read_file(n):
    print("reading file contents:")
    with open("notes.txt", "r") as file:
        for line in file:
            print(line.strip())
    return

n=int(input("enter the number of lines you want to enter: "))
file_creation(n)
read_file(n)
