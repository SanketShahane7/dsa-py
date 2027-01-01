# --- Get the two numbers from array whoes sum is 20

test_array = [4, 8, 9, 12, 15]


def two_sum(test_array):

    start_index = 0
    end_index = len(test_array) - 1
    target_num = 20

    while (start_index < end_index):

        sum = test_array[start_index] + test_array[end_index]

        if sum == target_num:
            return (test_array[start_index], test_array[end_index])
        elif sum < target_num:
            start_index += 1
        else:
            end_index -= 1


print("Numbers that have the target sum are ", two_sum(test_array))
