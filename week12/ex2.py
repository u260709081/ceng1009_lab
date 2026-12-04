def check_list(list1, list2):
    for element in list1:
        if element in list2:
            print(element)

check_list(
    [1, 2, 3, 4, 5],
    [4, 5, 6, 7, 8]
)