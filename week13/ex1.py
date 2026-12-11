text = input("Please enter a sentence: ")
frequency = {}

for c in text:
    c2 = c.lower()
    if c2 not in frequency:
        frequency[c2] = 0
    frequency[c2] += 1

for k, v in frequency.items():
    print(k, v)