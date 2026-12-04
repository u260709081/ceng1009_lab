def second_largest(lst):
    biggest = max(*lst)
    result = min(*lst)
    for element in lst:
        if element > result and element < biggest:
            result = element
    return result

print(second_largest([10,3,8,10,2]))