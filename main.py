from time import time

####### TEST INPUTS HERE
small = [1, 0, 1]
medium = [4, 2, 1, 3, 0, 1, 2]
edge_case = [0, 2, 0]
edge_case_2 = [0, 1, 0]


####### NAIVE SOLUTION HERE
def rain_water(histogram):
    total_water = 0

    for idx in range(1, len(histogram) - 1):
        left_values = histogram[:idx]
        left_max = max(left_values)
        print("Left max is: {0}".format(left_max))
        right_values = histogram[idx + 1:]
        right_max = max(right_values)
        print("Right max is: {0}".format(right_max))
        fill_mark = min(left_max, right_max)

        if fill_mark - histogram[idx] > 0:
            total_water += fill_mark - histogram[idx]

    return total_water


####### OPTIMIZED SOLUTION HERE
def optimized_rain_water(histogram):
    total = 0
    max_value = histogram[0]
    left_maxes = []

    for idx in range(len(histogram)):
        if histogram[idx] > max_value:
            print(max_value)
        left_maxes.append(max_value)

    max_value = histogram[-1]
    right_maxes = []

    for idx in range(len(histogram) - 1, -1, -1):
        if histogram[idx] > max_value:
            max_value = histogram[idx]
        right_maxes.append(max_value)
    right_maxes.reverse()

    for idx in range(len(histogram)):
        fill_mark = min(left_maxes[idx], right_maxes[idx]) - histogram[idx]
        total += fill_mark

    return total