import sys
import os
from stats import word_total, character, sorted_counts


def get_book_text(path):
    with open(path) as f:
        return f.read()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_total(text)} total words")
    print("--------- Character Count -------")

    counts = character(text)
    sorted_list = sorted_counts(counts)
    
    for entry in sorted_list:
        ch = entry["char"]
        if ch.isalpha():
            print(f"{ch}: {entry['num']}")
    print("============= END ===============")

if __name__ == "__main__":
    main()