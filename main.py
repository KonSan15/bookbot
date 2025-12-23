import sys
from stats import num_words, count_characters, dict_to_sorted_list
def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)

    word_count = num_words(book_text)
    character_counts = dict_to_sorted_list(count_characters(book_text)) 
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for item in character_counts:
        char = item["char"]
        num = item["num"]
        print(f"{char}: {num}")
    print("============= END ===============")
main()



