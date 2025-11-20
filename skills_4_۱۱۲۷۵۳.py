# how to reciver a string number
name = "Musa"
reciver_name = name[::-1]
print(reciver_name)

# 2 Write a program to find a factorial
n = int(input("Enter a number: "))
if n<0:
    print("This is a negative number ")
else:
    result = 1
    for i in range(1,n+1):
        result = result * i
        print(f"i = {i}, result = {result}")
# 3 How do you remove duplicates from a list?
lists = [1,2,2,3,2,3,43,23,2]
lists_item = list(set(lists))
print(lists_item)

# 4 print numbes from 1 to 10 using a loop
for a in range(1,11):
    print(a)
# 5 print numbes from 1 to 10 using a loop then sort to horizontal like a list
horizontaly_list = [i for i in range(1,11)]
print(horizontaly_list)
# then sperate even numbers
horizontaly_list_sperate = [i for i in range(1,11) if i % 2 == 0 ]
print("These are Even Numbers ==> ",horizontaly_list_sperate)
# Then sperate Odd numbers
horizontaly_list_sperate = [i for i in range(1,11) if not i % 2 == 0 ]
print("These are Even Numbers ==> ",horizontaly_list_sperate)

# 6 take a word the check if a word is palindrome
word = input("Enter a word: ")
if word == word[::-1]:
    print(f"{word}: The word is palindrome")
else:
    print(f"{word}:The word is not palindrome")
Hi friends, To night  I write some Python code.
.........

# how to reciver a string number
name = "Musa"
reciver_name = name[::-1]
print(reciver_name)

# 2 Write a program to find a factorial
n = int(input("Enter a number: "))
if n<0:
    print("This is a negative number ")
else:
    result = 1
    for i in range(1,n+1):
        result = result * i
        print(f"i = {i}, result = {result}")
# 3 How do you remove duplicates from a list?
lists = [1,2,2,3,2,3,43,23,2]
lists_item = list(set(lists))
print(lists_item)

# 4 print numbes from 1 to 10 using a loop
for a in range(1,11):
    print(a)
# 5 print numbes from 1 to 10 using a loop then sort to horizontal like a list
horizontaly_list = [i for i in range(1,11)]
print(horizontaly_list)
# then sperate even numbers
horizontaly_list_sperate = [i for i in range(1,11) if i % 2 == 0 ]
print("These are Even Numbers ==> ",horizontaly_list_sperate)
# Then sperate Odd numbers.
horizontaly_list_sperate = [i for i in range(1,11) if not i % 2 == 0 ]
print("These are Even Numbers ==> ",horizontaly_list_sperate)

# 6 take a word the check if a word is palindrome.

word = input("Enter a word: ")
if word == word[::-1]:
    print(f"{word}: The word is palindrome")
else:
    print(f"{word}:The word is not palindrome")