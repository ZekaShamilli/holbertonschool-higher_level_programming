#!/usr/bin/python3
def uniq_add(my_list=[]):
    total = 0
    seen = []
    for i in my_list:
        if i not in seen:
            seen.append(i)
            total += i
    return total
