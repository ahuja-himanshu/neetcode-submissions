from typing import List

def contains_duplicate(words: List[str]) -> bool:
    return len(set(words)) != len(words)
    # words_set = set(words)
    # if len(words_set) == len(words):
    #     return False
    
    # return True

    # duplicate_list = []
    # for word in words:
    #     if word in duplicate_list:
    #         return True
        
    #     duplicate_list.append(word)

    # return False

# do not modify code below this line
print(contains_duplicate(["hello", "world", "hello"]))
print(contains_duplicate(["hello", "world", "i", "am", "great"]))
print(contains_duplicate(["hello", "hello", "hello"]))
print(contains_duplicate(["Hello", "hellooo", "hello"]))
