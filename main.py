import sys
from stats import count_words, count_characters, make_list_of_characters_dict, sort_list_of_characters_dict

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_file_path = sys.argv[1]
    book_text = get_book_text(book_file_path)
    counted_words = count_words(book_text)
    counted_characters = count_characters(book_text)
    list_of_characters_dict = make_list_of_characters_dict(counted_characters)
    sorted_list_of_characters_dict = sort_list_of_characters_dict(list_of_characters_dict)
    # print(f"Found {counted_words} total words")
    # print(f"Characters stats {count_characters(book_text)}")
    # print(f"Characters stats {list_of_characters_dict}")
    # print(f"Characters stats sorted {sorted_list_of_characters_dict}")
    print_report(book_file_path, counted_words, sorted_list_of_characters_dict)


def get_book_text(book_file_path):
    with open(book_file_path) as f:
        return f.read()


def print_report(book_file_path, counted_words, sorted_characters):
    book_file_name = book_file_path.split("/")[-1]
    report = f"============ BOOKBOT ============\nAnalyzing book found at books/{book_file_name}...\n----------- Word Count ----------\nFound {counted_words} total words\n--------- Character Count -------\n"
    for character_dict in sorted_characters:
        if character_dict["char"].isalpha():
            report += f'{character_dict["char"]}: {character_dict["num"]}\n'

    report += "============= END ==============="

    print(report)



main()
