#!/usr/bin/python3
def print_matrix_integer(matrix=[[]]):
    for row in matrix:
        new_list = []
        for col in row:
            new_list.append("{:d}".format(col))
        print(" ".join(new_list))
