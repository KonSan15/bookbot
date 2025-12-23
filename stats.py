def num_words(text):
    return len(text.split())

def count_characters(text):
    char_dict = {}
    for char in "abcdefghijklmnopqrstuvwxyz":
        char_dict[char] = 0

    for char in text.lower():
        if char in char_dict:
            char_dict[char] += 1

    return char_dict

def dict_to_sorted_list(dictionary):
    def sort_on(items):
        return items["num"]

    dict_list = []
    for item in dictionary:
        dict_list.append({
            "char": item,
            "num": dictionary[item]
            })
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list
