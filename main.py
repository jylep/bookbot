import sys
from stats import get_word_count, get_character_count, dictionary_to_sorted_list

def get_book_text(file_path):
  with open(file_path) as f:
    return f.read()


def main():
  if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
  location = sys.argv[1]
  content = get_book_text(location)
  word_count = get_word_count(content)
  char_count_dictionary = get_character_count(content)
  sorted_char_count_list = dictionary_to_sorted_list(char_count_dictionary)
  print("============ BOOKBOT ============")
  print(f"Analyzing book found at {location}...")
  print("----------- Word Count ----------")
  print(f"Found {word_count} total words")
  print("--------- Character Count -------")
  for char_dict in sorted_char_count_list:
    print(f"{char_dict["char"]}: {char_dict["num"]}")
  print("============= END ===============")


main()