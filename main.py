def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def main():
    text = get_book_text("./books/frankenstein.txt")
    split_text = text.split()
    word_count = 0
    for i in split_text:
        word_count += 1
    count = str(word_count)
    print(f"Found {count} total words")

main()

