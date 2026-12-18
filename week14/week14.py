#### EXERCISE 1
f = open("studentdata.txt", "r")
c = f.read()
f.close()

for line in c.splitlines():
    parts = line.split(" ")
    name = parts[0]
    total = 0
    amount = len(parts) - 1
    for score in parts[1:]:
        total += int(score)
    print(f"{name}: {total / amount}")

### EXERCISE 2
f = open("studentdata.txt", "r")
c = f.read()
f.close()

for line in c.splitlines():
    parts = line.split(" ")
    name = parts[0]
    min_score = int(parts[1])
    max_score = int(parts[1])
    for score in parts[1:]:
        if int(score) < min_score:
            min_score = int(score)
        if int(score) > max_score:
            max_score = int(score)
    print(f"{name}, min: {min_score}, max: {max_score}")

#### EXERCISE3
import turtle
scr = turtle.Screen()
tes = turtle.Turtle()
tes.speed(0)

f = open("mystery.txt", "r")
c = f.read()
f.close()

for line in c.splitlines():
    line = line.strip()
    if line == "UP":
        tes.penup()
    elif line == "DOWN":
        tes.pendown()
    else:
        coords = line.split(" ")
        tes.goto(int(coords[0]), int(coords[1]))

#scr.exitonclick()

#### EXERCISE 4
numbers = []
while len(numbers) < 5:
    numbers.append(int(input("Say a number to add> ")))

with open("sample.file", "w") as f:
    f.write(" ".join([str(n) for n in numbers]))

with open("sample.file", "r") as f:
    parts = f.read().split(" ")
    total = 0
    for part in parts:
        total += int(part)
    print(total)

### EXERCISE 5
with open("python_text.txt", "r") as f:
    print("File has ", f.read().count("Python"), " Python's")

## EXERCISE 6
with open("students.txt", "r") as f:
    students = f.read().splitlines()
    students.sort()
    with open("sorted_students.txt", "w") as f:
        f.write("\n".join(students))

### EXERCISE 7
def remove_blank_lines(source, destination):
    f1 = open(source, "r")
    f2 = open(destination, "w")

    lines = []
    for line in f1.readlines():
        if line.strip() == "": continue
        lines.append(line)
    f2.writelines(lines)

remove_blank_lines("sorted_students.txt", "sorted_students2.txt")

### EXERCISE 8

def filter_even(filename):
    with open(filename, "r") as f:
        content = f.read()
        for part in content.split(" "):
            if part.isdecimal():
                if int(part) % 2 == 0:
                    print(part, end="")

filter_even("sample.file")