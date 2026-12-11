def wordCount(text):
    frequency = {}
    for word in text.split(" "):
        if word.lower() not in frequency:
            frequency[word.lower()] = 0
        frequency[word.lower()] += 1
    return frequency

def mostCommon(count):
    top_word = ""
    top_count = 0
    for k, v in count.items():
        top_word = k
        top_count = v
        break
    for k, v in count.items():
        if v > top_count:
            top_word = k
            top_count = v
    return top_word

def palindromeWords(count):
    result = []
    for k, v in count.items():
        if len(k) < 2: continue
        if k[::-1] != k: continue
        result.append(k)
    return result

text = "Anna ve Ali kayak yaptı ve Anna çok güldü ve kayak bitti"
counts = wordCount(text)
print(counts)
print("Most common:", mostCommon(counts))
print("Palindromes:", palindromeWords(counts))