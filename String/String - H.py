text = input()
mid = int(len(text)/2)

text = list(text)
half = text[mid:]

for i in range(mid):
    text.pop()

half = half[::-1]

half.append(input())

half = half[::-1]

text.append(''.join(half))

print(''.join(text))