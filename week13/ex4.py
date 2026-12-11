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