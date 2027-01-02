def single_number(nums):
    result = 0
    for n in nums:
        result ^= n
    return result


print(single_number([2, 2, 1]))        # 1
print(single_number([4, 1, 2, 1, 2]))  # 4
