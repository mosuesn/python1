palindrome = input()
print('NO' if palindrome.count('a')%2 != 0 and palindrome.count('b')%2 !=0 else 'YES')