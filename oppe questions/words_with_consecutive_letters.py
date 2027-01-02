def words_with_consecutive_letters(words):
    resulted_lst=[]
    for i in words:
        word=i.lower()
        for j in range(len(word)-1):
            if word[j]==word[j+1]:
                resulted_lst.append(i)
                break
    return resulted_lst
