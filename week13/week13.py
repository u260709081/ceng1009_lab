############################ EX1
text = input("Please enter a sentence: ")
frequency = {}

for c in text:
    c2 = c.lower()
    if c2 not in frequency:
        frequency[c2] = 0
    frequency[c2] += 1

for k, v in frequency.items():
    print(k, v)

############################ EX2
def add_fruit(inventory, fruit, quantity=0):
    if fruit not in inventory:
        inventory[fruit] = 0
    inventory[fruit] += quantity

# Create a new empty inventory
new_inventory = {}
# Add 10 strawberries
add_fruit(new_inventory, 'strawberries', 10)
# Test that 'strawberries' is in the inventory
print('strawberries' in new_inventory) # Expected: True
# Test that the quantity of strawberries is 10
print(new_inventory['strawberries']) # Expected: 10
# Add 25 more strawberries
add_fruit(new_inventory, 'strawberries', 25)
# Test that the quantity of strawberries is now 35 (10 + 25)
print(new_inventory['strawberries']) # Expected: 35
# Add a fruit with no quantity (defaults to 0)
add_fruit(new_inventory, 'bananas')
# Test that 'bananas' has quantity 0
print(new_inventory['bananas']) # Expected: 0

############################ EX3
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

############################ EX4
grades = {
    "Ayşe": [85, 92, 78], 
    "Mehmet": [55, 61, 48],
    "Zeynep": [90, 88, 95], 
    "Can": [70, 65, 80]
}

def average(scores):
    result = 0
    for score in scores:
        result += score
    return result / len(scores)

def getMark(avg):
    if avg < 60:
        return "F"
    elif avg < 70:
        return "D"
    elif avg < 80:
        return "C"
    elif avg < 90:
        return "B"
    else:
        return "A"

def reportCard(grades):
    for key, value in grades.items():
        avg = average(value)
        mark = getMark(avg)
        print(key, avg, mark)

reportCard(grades)

def topStudent(grades):
    top_student = ""
    top_mark = 0
    for k, v in grades.items():
        top_student = k
        top_mark = average(v)
        break
    for k, v in grades.items():
        if average(v) > top_mark:
            top_mark = average(v)
            top_student = k
    return top_student

print(topStudent(grades))

def addScore(grades, name, score):
 grades[name].append(score)
ayse = grades["Ayşe"]
addScore(grades, "Ayşe", 100)
print(ayse)

############################ EX5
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