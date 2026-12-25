def divide(a, b):
    try:
        print("Program is starting!")
        result = a / b
        print("Result:", result)
    except ZeroDivisionError:
        print("Cannot divide by zero")
    print("Finished!")

divide(10, 4)
divide(5, 0)

def readposint():
    number = None
    while number == None:
        try:
            inputted_num = int(input("Enter positive number> "))
            if inputted_num <= 0:
                print("Please enter valid positive number!")
            else:
                number = inputted_num
        except ValueError:
            print("Please enter valid positive number!")
    return number

print(readposint())

def calculate(text):
    parts = text.split(" ")
    if len(parts) != 3:
        return "Hatalı ifade"
    numA = None
    numB = None
    try:
        numA = float(parts[0])
        numB = float(parts[2])
    except ValueError:
        return "Sayı değil"
    
    op = parts[1]
    if op not in ["+", "-", "*", "/"]:
        return "Bilinmeyen işlem"
    
    if op == "+":
        return numA + numB
    elif op == "-":
        return numA - numB
    elif op == "*":
        return numA * numB
    else:
        try:
            return numA / numB
        except ZeroDivisionError:
            return "Sıfıra bölünemez"

while True:
    command = input("İşlem (çıkmak için q): ")
    if command == "q":
        break
    print(calculate(command))

def process(data, index):
    try:
        value = data[index]
        result = 100 / value
    except IndexError:
        print("Geçersiz indeks")
    except ZeroDivisionError:
        print("Sıfıra bölme")
    else:
        print("Sonuç:", result)
    finally:
        print("İşlem tamam")
nums = [4, 0, 5]
process(nums, 0)
process(nums, 1)
process(nums, 7)

prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
def totalCost(prices, cart):
    total_cost = 0
    for k, v in cart.items():
        try:
            total_cost += int(v) * prices[k]
        except ValueError:
            print("Skipping", k, "as", v, "is not a number")
        except KeyError:
            print("Skipping", k, "as it doesnt exist")
    return total_cost

print("Total cost:", totalCost(prices, cart))

def withdraw(balance, amount):
    if amount > balance:
        raise ValueError("Yetersiz bakiye")
    if amount <= 0:
        raise ValueError("Tutar pozitif olmalı")
    return balance - amount

balance = 500
while True:
    try:
        cmd = input("Enter amount> ")
        if cmd == "q":
            break
        amount = int(cmd)
        balance = withdraw(balance, amount)
    except ValueError as e:
        print(e)

def c(x):
    print("c başladı")
    result = 10 // x
    print("c bitti")
    return result
def b(x):
    print("b başladı")
    value = c(x)
    print("b bitti")
    return value
def a(x):
    try:
        print("a başladı")
        v = b(x)
        print("Sonuç:", v)
    except ZeroDivisionError:
        print("a hatayı yakaladı")
    print("a bitti")
a(2)
print("---")
a(0)