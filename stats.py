def count_words(text):
    words = text.split()
    return len(words)


def count_characters(text):
    characters = {}
    text = text.lower()
    words = text.split()

    for word in words:
        for character in word:
            if character in characters:
                characters[character] += 1
            else:
                characters[character] = 1
    return characters


def make_list_of_characters_dict(characters):
    list_of_characters_dict = []
    for character in characters:
        list_of_characters_dict.append({"char": character, "num": characters[character]})
    return list_of_characters_dict


def sort_on(items):
    return items["num"]


def sort_list_of_characters_dict(characters):
    characters.sort(reverse=True, key=sort_on)
    return characters


