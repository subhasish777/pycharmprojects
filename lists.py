#fruits = ["mango", "kiwi", "dragonfruit", "blackberry", "papaya"]
#i=-1
#while i>=-5:
#    print(f"The last fruit in the list is {fruits[i]}")
#    i=i-1

#slicing
'''
numbers = [
  1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
  11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
  21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
  31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
  41, 42,43,44,45,46,47,48,49, 50
]

#print(f"even numbers = {numbers[1:50:2]}")

firstpaart=numbers[0:25:1]
#print(firstpaart)
secondpart=numbers[25:50:1]

firstpaart.extend(secondpart)
#print(secondpart)



firstpaart.insert(26,99)
print(firstpaart)
print(len(firstpaart))

'''

numbers = [17, 3, 88, 42, 59, 6, 31, 74, 25, 90]
months = [
  "September", "March", "November", "June",
  "January", "August", "April", "December",
  "May", "October", "February", "July"
]

#numbers.reverse()
#months.reverse()

months.sort(reverse=True)
numbers.sort()

print(numbers)
print(months)

print(numbers.count(31))
print(months.count("December"))


print("December" in months)