def get_book_text(fpath):
    with open(fpath) as f:
        return f.read().lower()

def counter(s_string):
    dict={}
    for i in s_string:
        if i not in dict:
            dict[i]=1
        else:
            dict[i]+=1

    return dict

def sort_on(count):
    sorted_dict = dict(sorted(count.items(), key=lambda x: x[1], reverse=True))
    return sorted_dict