palindrome = input()
mid = len(palindrome)/2-0.5

if len(palindrome) == 1:
    print('YES')
elif len(palindrome)%2 == 0: # even
    if palindrome[0:int(mid+0.5)] == ''.join(reversed(palindrome[int(mid+0.5):])):
        print('YES')
    else: print('NO')
else: # odd
    mid = int(mid)
    if palindrome[0:mid] == ''.join(reversed(palindrome[mid+1:])):
        print('YES')
    else: print('NO')