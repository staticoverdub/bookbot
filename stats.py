# this one just contains a funciton that counts words.

def num_words(book_text):
    words = book_text.split()
    return len(words)

def char_counter(book_text):
    chars = {}
    
    for character in book_text:
        if character.lower() in chars.keys():
            chars[character.lower()] += 1
        else:
            chars[character.lower()] = 1
    sorted_items_desc = sorted(chars.items(), key=lambda item: item[1], reverse=True)
    return sorted_items_desc