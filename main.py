from stats import get_num_words
from stats import char_count
from stats import char_final_sort
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    count_char = char_count(text)
    final_char = char_final_sort(count_char)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in final_char:
        if item["char"].isalpha():
          print(item["char"] + ": " + str(item["num"]))
    print("============= END ===============")

main()

