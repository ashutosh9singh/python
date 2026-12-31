suffixes = [
    'wards', 'ations', 'ation', 'tions', 'tion', 'asions',
    'asion', 'sions', 'sion', 'ment', 'ness', 'ship',
    'hood', 'able', 'ible', 'less', 'ward', 'wise', 'ion', 'ity',
        'age',
    'ize', 'ise', 'ify', 'ate', 'ful', 'ous', 'ish', 'ive', 'ing',
        'ers', 'er',
    'or', 'ty', 'en', 'ic', 'al', 'ly'
]
with open(filename,"r") as f:
    for line in f:
        words=line.split()
        stemmed_words=[]
        for word in words:
            for suf in suffixes:
                if word.endswith(suf):
                    word=word[:-len(suf)]
                    break
            stemmed_words.append(word)
        print(" ".join(stemmed_words))
