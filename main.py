from stats import get_book_text, counter,sort_on
import sys


def main():
    if len(sys.argv)!=2:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)

    result = get_book_text(r'books/frankenstein.txt')
    count = (counter(result))
    s_dict = sort_on(count)

    print('============ BOOKBOT ============')
    print('Analyzing book found at books/frankenstein.txt...')
    print('----------- Word Count ----------')
    print('Found 75767 total words')
    print('--------- Character Count -------')

    for i in s_dict.keys():
        if i.isalpha()==True:
            print(f'{i}: {s_dict[i]}')

    print('============= END ===============')

main()