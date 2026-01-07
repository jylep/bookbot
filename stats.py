def get_word_count(content: str):
  """
  Returns the number of words in the given string content
  """
  word_list = content.split()
  return len(word_list)

def get_character_count(content: str):
  """
  Returns a dictionary of letters with the lowercased letter as key and
  the number of time that letter appears in the given string content
  """
  
  character_dictionary = {}
  
  # initiate or increase letter count
  for char in content:
    lowercased_char = char.lower()
    if lowercased_char in character_dictionary:
      character_dictionary[lowercased_char] += 1
    else:
      character_dictionary[lowercased_char] = 1

  return character_dictionary

def dictionary_to_sorted_list(char_dictionary: dict[str, int]):
  char_dict_list = []
  for char, count in char_dictionary.items():
    # if char is not alphanumerical, skip
    if not char.isalpha():
      continue
    else:
      # create the character dictionary
      char_dict = { "char": char, "num": count }
      # add the character to the list
      char_dict_list.append(char_dict)
  
  # Once the list of singular character dictionaries is created
  # sort it.
  def sort_on(items):
    return items["num"]
  
  char_dict_list.sort(reverse=True, key=sort_on)
  return char_dict_list


