num = 49
a = [2, 6, 7, 18, 29, 36, 49]

middle_index = len(a)//2

while True:
    middle = a[middle_index]
    print(middle, middle_index)
    if middle == num: break
    elif num < middle: middle_index //= 2
    else: middle_index += (len(a)-middle_index)//2
    middle_index = int(middle_index)

print(f"index: {middle_index}")