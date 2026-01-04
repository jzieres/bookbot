
from stats import word_count, char_count, sort_dictionary
import sys

# input a path and return 
def get_book_text(path):
        with open(path) as f:
            word_list = f.read()
        return word_list

def main():
    if len(sys.argv) <2:
         print("Usage: python3 main.py <path_to_book>")
         sys.exit(1)

    else:      
        path = sys.argv[1]
        string = get_book_text(path)
        #print(f"Found {word_count(string)} total words")
        #print(char_count(string))
        #sort_dictionary(char_count(string))

        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {path}...")
        print("----------- Word Count ----------")
        print(f"Found {word_count(string)} total words")
        print("--------- Character Count -------")
        for key, value in sort_dictionary(char_count(string)):
            print(f"{key}: {value}")
        print("============= END ===============")
        
    

if __name__ == "__main__":
    main()


