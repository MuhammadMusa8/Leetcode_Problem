def running_sum(nums):
    out = []
    total = 0
    for n in nums:
        total += n
        out.append(total)
    return out


print(running_sum([1, 2, 3, 4]))     # [1, 3, 6, 10]
print(running_sum([3, 1, 2, 10, 1])) # [3, 4, 6, 16, 17]
