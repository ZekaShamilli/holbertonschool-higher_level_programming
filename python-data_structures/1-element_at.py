#!/usr/bin/python3
def element_at(my_list, idx):
    if my_list[idx] < 0:
        return None
    elif idx < 0 or idx >=  len(my_list):
        return None
    else:
        print("Element at index {} is {}".format(idx, my_list[idx]))