# Write a Python script to create a list of first N natural numbers.
'''a = int(input('Enter a number :'))
for b in range(1,a+1):
    c=[b]
    print(c)'''

# Write a Python script to create a list of first N odd natural numbers.
'''a = int(input('Enter a number :'))
for b in range(1,a+1,2):
    c=[b]
    print(c)'''

#  Write a Python script to create a list of first N even natural numbers.
'''a = int(input('Enter a number :'))
for b in range(1,a+1):
    if (b%2==0):
        b=[b]
        print(b)'''

#  Write a Python script to find the greatest number in a given list of numbers.
'''a = [2,6,5,48,75,96,54,85,23,12,4,5]
b=max(a)
print(b)'''

# Write a Python script to find the smallest number in a given list of numbers.
'''a = [2,6,5,48,75,96,54,85,23,12,4,5]
b=min(a)
print(b)'''

#  Write a Python script to calculate the sum of elements in a given list of numbers.
'''a = [2,6,5,48,75,96,54,85,23,12,4,5]
print(sum(a))'''

# Write a Python script to remove all non int values from a list.
'''a = [2,"a",5,'d',75,6,'c',5,'f',12,4,5]
for i in a:
    if isinstance(i,int):
     print(i)'''

# Write a Python script to print distinct elements along with their frequencies of occurrence in the list.
'''from collections import Counter
my_list = [1,2,3,4,4,5,5,4,3,2,1]
ele=Counter(my_list)
print(ele)'''

# Write a Python script to print indices of all occurrences of a given element in a given list.
'''my_list = [1,2,3,4,4,5,5,4,3,2,1]
a = 2
b = []
for i in range(len(my_list)):
    if my_list[i]==a:
        b.append(i)
print(b)'''

# Write a python script to sort a list.
'''my_list = [1,2,3,4,4,5,5,4,3,2,1]
print(sorted(my_list))'''

# COMPLETE ASSIGNMENT_14