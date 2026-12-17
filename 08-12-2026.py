'''
Find common elements between two lists without using set intersection.
'''

list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]

common = set(list1).intersection(set(list2))

print("Common Elements:", common)