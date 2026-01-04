# get word count from list
def word_count(string):
    num_words = len(string.split())
    return num_words

# return a chartacter count
def char_count(string):
    char_dict = {}
    for char in string:
        c = char.lower()
        if c in char_dict:
            char_dict[c] += 1
        else:
            char_dict[c] = 1
    return char_dict

#Sort dictionary
def sort_dictionary(dict):
     alpha_filter = {}
     sorted_dict = {}
     for char in dict:
        if char.isalpha() == True:
            alpha_filter[char] = dict[char]
            sorted_dict = sorted(alpha_filter.items(), key=lambda item: item[1], reverse=True)
     return sorted_dict

