my_list = list(map(int, input().split()))

while len(my_list) > 2:
    my_list = [(my_list[i:i+2] + ([float('-inf')]*2))[:2] for i in range(0, len(my_list), 2)]
    for index, (a, b) in enumerate(my_list):
        if a < b:
            a, b = b, a
        my_list[index] = a

print(my_list[0])