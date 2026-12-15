def count_words_file(file_name):
    try:
        print("reading file contents...")
        with open(file_name, "r") as file:
            data=file.read()
            words=data.split()
            word_count=len(words)
        print(f"the file contain {word_count} words")
    
    except FileNotFoundError:
        print("sample.txt was not found")
    return
    
file_name=input("enter the file name to search: ")    
count_words_file(file_name)
