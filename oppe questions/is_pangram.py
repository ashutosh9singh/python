def is_pangram(text: str) -> bool:
    text=text.lower()
    text_lst=list(text.replace(" ",""))
    text_lst=set(text_lst)
    is_pangram=1
    for i in ("abcdefghijklmnopqrstuvwxyz"):
        if(i in text):
            continue
        else:
            is_pangram=0
            break
    if(is_pangram):
        return True
    else:
        return False
