from stats import get_num_words
from stats import char_count
from stats import char_final_sort

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def main():
    text = get_book_text("./books/frankenstein.txt")
    num_words = get_num_words(text)
    count_char = char_count(text)
    final_char = char_final_sort(count_char)
    return final_char

main()

