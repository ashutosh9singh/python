def shuffle_sentence(sentence, order):
    words=sentence.split()
    shuffle_lst=[]
    for i in order:
        shuffle_lst.append(words[i])
    return " ".join(shuffle_lst)
