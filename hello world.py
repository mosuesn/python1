# ======= hello world =======
print("hello world")

# ======= data types=======
str("hello") # str
int("3") # int
float("3.14") # float  
bool("True") # bool

print(type("hello")) # <class 'str'>
print(type(3)) # <class 'int'>
print(type(3.14)) # <class 'float'>
print(type(True)) # <class 'bool'>

# ======= variables =======
width = 6767
height = 1212
print(f"area = {width * height}") # area = 8176404
print(f"perimeter = {2 * (width + height)}") # perimeter = 15958

# ======= operators =======
print(5 + 3) # 8
print(5 - 3) # 2
print(5 * 3) # 15
print(5 / 3) # 1.67
print(5 // 3) # 1
print(5 % 3) # 2
print(5 ** 3) # 125

# ======= comparison operators =======
print(5 == 3) # False
print(5 != 3) # True
print(5 > 3) # True
print(5 < 3) # False
print(5 >= 3) # True
print(5 <= 3) # False


# ======= conditional statements =======
food = 35
if food > 30:
    print("You have enough food") # You have enough food
print("done")

followers = 456789
if followers >= 1000000:
    print("You are a celebrity")
elif followers >= 100000:
    print("You are a famous person")
elif followers >= 10000:
    print("You are a popular person")

age = 15
student = True
if age < 12 and student:
    print("Free entry")
elif age < 18 or student:
    print("Discounted entry")
else:
    print("Full price entry")

score = 70
if score >= 80:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 60:
    print("Grade: C")
elif score >= 50:
    print("Grade: D")
else:
    print("Grade: F")

# ======= loops =======
for i in range (3, 9, 2):
    print(i)

num = 0
while num < 5:
    print(num)
    num+=1

for num in range(10):
    if num % 3 == 0:
        print('AAA')
        print('---')
    print('BBB')
print('CCC')

for num in range(5):
    print('Counting', num)
    print('---------------')
    for current_number in range(1, num):
        print(current_number)
    print('--End of Loop--')

# ======= list =======
fruits = ["apple", "banana", "orange"] # in
print("apple" in fruits)

hero = [4, 2, 6, 1, 8, 8, 3, 2] # list indexing
print(hero[1:6:2])

greeting = "Hello my friend".split("l") # splitting
print(greeting)

print([5]*10)

items = ["mangosteen", 3, False].append(6.7) # appending
print(items)

unsorted = [5, 7, 9, 1, 3, 2] # sorting ints
unsorted.sort()
unsorted.sort(reverse=True)
print(unsorted)

unsorted_str = ['A', 'a', '3', 'aA'] # sorting string ASCII code
unsorted_str.sort()
print(unsorted_str)

a = [1, 2, 3] # copying
b = a.copy()
print(b)

list1 = ['a', 'b', 'c'] # removing brackets
print(*list1)

list2 = ["Bird", 28, True]
for index, element in enumerate(list2): # in loops (enumerate)
    print(index, element)

# ======= string =======
print("First line \nSecond Line") # \n newline
print("Name:\tAlice") # \t tab
print("Helloo\b") # \b backspace

print("C:\\Users\\Name") # type a backslash
print('It\'s') # type a single quote
print("\"Hi\"") # type a double quote

print(r"Raw String: C:\new_folder\test.txt") # r b4 string ignores all backslashes

# slicing
print("sentence"[2:8])
print("sentence"[2:11:3])
print("sentence"[-4:])
print("sentence"[-2:-6:-1])

# formatting
apple = 20
price = 50
print(f"There are {apple} apples; {price} baht each")

# conditional
if "LoC" not in "Leagues of Code":
    print("A")
else: print("B")

# string manipulation
print("HellO wOrLd".upper())
print("HellO wOrLd".lower())

s = "LOC"
print("_".join(s))
s = "abacbc"
print(s.find("b"))
s = "hello World"
print(s.replace("l", "1"))

# isdigit
s = "34"
print(s.isdigit())

# ======= containers =======
# dictionary
{'key': 'value'}
price = {
    "banana": 59,
    "blueberry": 79,
    "cherry": 99,
    "tomato": 49
}
print(price)
print(price["banana"])
print(price.get("watermelon", "price not found"))

price.pop("blueberry")
price.popitem()
print(price)

# fromkeys
keys = ['a', 'b', 'c']
alphabet = dict.fromkeys(keys, None)
print(alphabet)

# sets
animals = {"dog", "cat", "duck"}
animals.add("frog")
animals.update(["fox", "bird"])
animals.remove("duck")
print(animals)

# set operations
A = {1, 2, 3}
B = {2, 3, 4}
print(A | B)
print(A & B)
print(A - B)