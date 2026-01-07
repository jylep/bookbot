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