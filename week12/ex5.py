def filter_range(lst):
    result = []
    for element in lst:
        if 10 <= element <= 50:
            result.append(element)
    return result

print(filter_range([0,1,2,3,4,45,10,11,9,80,49,50,38,100]))