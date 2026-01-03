from stats import num_words, char_counter
import sys

# print(sys.argv)

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    if len(sys.argv) == 2:
        path_var = sys.argv[1]
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_text = get_book_text(path_var)
    # print(f"Found {num_words(book_text)} total words")
    char_counts = (char_counter(book_text))
    
    # This next section prints the report...
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_var}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words(book_text)} total words")
    print("--------- Character Count -------")
    
    for k, v in char_counts:
        if k.isalpha():
            print(f"{k}: {v}")
        else:
            continue
        
    print("============= END ===============")

main()