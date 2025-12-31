def get_num_words(text):
    split_text = text.split()
    word_count = 0
    for i in split_text:
        word_count += 1
    w_count = str(word_count)
    return w_count

def char_count(s):
    c_count = {}
    for char in s.lower():
        if char not in c_count:
            c_count[char] = 1
        else:
            c_count[char] += 1
    return c_count

def sort_on(c_count):
    return c_count["num"]

def char_final_sort(c_count):

    char_count_list = []

    for char in c_count:
        num = c_count[char]
        char_dic = {}
        char_dic["char"] = char
        char_dic["num"] = num
        char_count_list.append(char_dic)

    char_count_list.sort(reverse=True, key=sort_on)
    return char_count_list
