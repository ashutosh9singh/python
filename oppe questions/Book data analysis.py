def get_short_books(book_data:list) -> set:
    short_books=set()
    for i in range(len(book_data)):
        if (book_data[i][1])<200:
            short_books.add(book_data[i][0])
    return short_books

def get_medium_books(book_data:list) -> set:
    med_books=set()
    for i in range(len(book_data)):
        if ((book_data[i][1])<=500 and book_data[i][1]>=200):
            med_books.add(book_data[i][0])
    return med_books

def get_pages_by_isbn(book_data:list, isbn: str) -> int:
    for i in range(len(book_data)):
        if isbn==book_data[i][0]:
            return book_data[i][1]
    return None


def count_by_language(book_data:list) -> dict:
    counts={}
    for i in range(len(book_data)):
        lang=book_data[i][2]
        if lang in counts:
            counts[lang]+=1
        else:
            counts[lang]=1
    return counts


def total_pages_in_genre_lang(book_data:list, genre:str, lang:str) -> int:
    sum=0
    for i in range(len(book_data)):
        if book_data[i][3] == genre:
            if book_data[i][2]==lang:
                pages=book_data[i][1]
                sum=sum+pages
    return sum
