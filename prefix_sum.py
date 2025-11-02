# Prefix Sum (Cumulative Sum)
def prefix_sum(array):
    if len(array) < 2:
        return array
    pre_sum = 0                                              # O(1)
    for idx in range(len(array)):                         # O(n)
        pre_sum+=array[idx]
        array[idx] = pre_sum
    return array

array_data_1 = [1, 2, 3, 4, 5]
array_data_2 = [0, 0, 0]
array_data_3 = [-1, -2, -3, -4]
array_data_4 = [10]
array_data_5 = []
array_data_6 = [1, 2, -3, 4, -5]
array_data_7 = [1, -2, 0, 4, 5]

print("Case1: Cumulative Sum is :", prefix_sum(array_data_1))
print("Case2: Cumulative Sum is :", prefix_sum(array_data_2))
print("Case3: Cumulative Sum is :", prefix_sum(array_data_3))
print("Case4: Cumulative Sum is :", prefix_sum(array_data_4))
print("Case5: Cumulative Sum is :", prefix_sum(array_data_5))
print("Case6: Cumulative Sum is :", prefix_sum(array_data_6))
print("Case7: Cumulative Sum is :", prefix_sum(array_data_7))

# Time Complexity: O(n)
# Space Complexity: O(1)