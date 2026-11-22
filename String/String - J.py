text = input()
mid = int(len(text)/2)

text = list(text)
half = text[mid:]

for _ in range(mid):
    text.pop()

for i in range(mid):
    half.append(text[i])

print(''.join(half))