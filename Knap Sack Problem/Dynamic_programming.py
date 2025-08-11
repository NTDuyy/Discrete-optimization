#!/usr/bin/python
# -*- coding: utf-8 -*-
import numpy as np
from collections import namedtuple
Item = namedtuple("Item", ['index', 'value', 'weight'])

def solve_it(input_data):
    lines = input_data.split('\n')
    firstLine = lines[0].split()
    item_count = int(firstLine[0])
    capacity = int(firstLine[1])

    matrix = np.zeros((item_count + 1, capacity + 1))
    item_list = lines[1:len(lines) - 1]
    for i in range(1, matrix.shape[0]):
        current_item = item_list[i - 1].split()
        value = int(current_item[0])
        weight = int(current_item[1])
        for j in range(1, matrix.shape[1]):
            if j - weight < 0:
                choosing = 0
                not_choosing = matrix[i - 1][j]
            else:
                choosing = matrix[i - 1][j - weight] + value
                not_choosing = matrix[i - 1][j]
            matrix[i][j] = max(choosing, not_choosing)
    solution = [0 for i in item_list]
    current = capacity

    solution = [0] * item_count
    j = capacity
    total_value = 0
    for i in range(item_count, 0, -1):
        value, weight = map(int, item_list[i - 1].split())
        if matrix[i][j] != matrix[i - 1][j]:
            solution[i - 1] = 1
            total_value += value
            j -= weight

    output_data = str(total_value) + ' ' + str(0) + '\n'
    output_data += ' '.join(map(str, solution))
    return output_data



if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        file_location = sys.argv[1].strip()
        with open(file_location, 'r') as input_data_file:
            input_data = input_data_file.read()
        print(solve_it(input_data))
    else:
        print('This test requires an input file.  Please select one from the data directory. (i.e. python solver.py ./data/ks_4_0)')

