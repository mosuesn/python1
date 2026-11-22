var = input()
evens = []
mylist = list(map(int, input().split()))
for n in mylist:
    if n % 2 == 0:
        evens.append(n)

print(" ".join(map(str, evens)))