def reverse_slice(s):
    return s[::-1]


def reverse_two_pointer(s):
    chars = list(s)
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)


print(reverse_slice("hello"))        # olleh
print(reverse_two_pointer("github"))  # buhtig
