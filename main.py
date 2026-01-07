from stats import get_word_count, get_character_count

def get_book_text(file_path):
  with open(file_path) as f:
    return f.read()


def main():
  content = get_book_text("books/frankenstein.txt")
  word_count = get_word_count(content)
  print(f"Found {word_count} total words")
  letter_dictionary = get_character_count(content)
  print(letter_dictionary)



main()