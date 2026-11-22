am = int(input())
list_a, list_b = list(map(int, input().split())), list(map(int, input().split()))
combined = []

for i in range(am):
    combined.append(list_a[i])
    combined.append(list_b[i])

print(" ".join(map(str, combined)))