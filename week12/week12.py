###################### EXERCISE 1
list1 = [1, 2, 3, 4]
list2 = ["Red", "Green", "Black"]

def combine(lst1, lst2):
    return lst1+lst2
print(combine(list1, list2))

###################### EXERCISE 2
def check_list(list1, list2):
    for element in list1:
        if element in list2:
            print(element)

check_list(
    [1, 2, 3, 4, 5],
    [4, 5, 6, 7, 8]
)

###################### EXERCISE 3
def is_palindrome(lis):
    return lis == lis[::-1]

print(is_palindrome([1, 2, 1]))

###################### EXERCISE 4
def second_largest(lst):
    biggest = max(*lst)
    result = min(*lst)
    for element in lst:
        if element > result and element < biggest:
            result = element
    return result

print(second_largest([10,3,8,10,2]))

###################### EXERCISE 5
def filter_range(lst):
    result = []
    for element in lst:
        if 10 <= element <= 50:
            result.append(element)
    return result

print(filter_range([0,1,2,3,4,45,10,11,9,80,49,50,38,100]))