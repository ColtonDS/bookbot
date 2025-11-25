def get_num_words(text):
    split_text = text.split()
    word_count = 0
    for i in split_text:
        word_count += 1
    count = str(word_count)
    print(f"Found {count} total words")
