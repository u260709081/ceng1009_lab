translation = {
    "sir": "matey",
    "hotel": "fleabag inn",
    "student": "swabbie",
    "madam": "proud beauty",
    "professor": "foul blaggart",
    "hello": "avast",
    "students": "swabbies"
}

def translator(english_sentence):
    result = ""
    for word in english_sentence.split(" "):
        result += translation.get(word, word)
        result += " "
    return result

print(translator("hello there students"))