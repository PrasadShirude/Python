nums = [2, 5, 6, 8, 15]
print("List of numbers is: ", nums)

names = ["Prasad", "Raj", "Aadesh", "Nilesh", "Yash", "Anuj"]
print("List of strings is: ", nums)

# 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.
print("1. Program to get squares of each number from list using map() in lambda function")
squareOfNums = list(map(lambda No : No**2, nums))
print("Squares of numbers is: ", squareOfNums)

# 2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.
print("\n2. Program to get even number fron list using filter() in lambda function")
evenNums = list(filter(lambda No : No % 2 == 0, nums))
print("Even numbers are: ", evenNums)

# 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.
print("\n3. Program to get even number fron list using filter() in lambda function")
oddNums = list(filter(lambda No : No % 2 != 0, nums))
print("Odd numbers are: ", oddNums)

from functools import reduce
# 4.  Write a lambda function using reduce() which accepts a list of numbers and returns a addition numbers.
print("\n4. Program to get sum number fron list using reduce() in lambda function")
sumOfAllNums = reduce(lambda No1, No2: No1 + No2, nums)
print("Sum of all numbers: ", sumOfAllNums)

# 5. Write a lambda function using reduce() which accepts a list of numbers and returns maximum element.
print("\n5. Program to get maximum number fron list using reduce() in lambda function")
maxNum = reduce(lambda No1, No2: No1 if No1 > No2 else No2, nums)
print("Maximum number of all numbers: ", maxNum)

# 6. Write a lambda function using reduce() which accepts a list of numbers and returns minimum element.
print("\n6. Program to get minimum number fron list using reduce() in lambda function")
minNum = reduce(lambda No1, No2: No1 if No1 < No2 else No2, nums)
print("Minimum number of all numbers: ", minNum)

# 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings of having length greater than 5.
print("\n7. Program to get string of length greater than 5 from list using filter() in lambda function")
filteredList = list(filter(lambda name : len(name) > 5, names))
print("String having length greater than 5 from list: ", filteredList)

# 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers divisible by 3 and 5.
print("\n8. Program to get numbers divisible by 3 and 5  fron list using filter() in lambda function")
checkDivisiblityBy3And5 = list(filter(lambda No : No % 3 == 0 and No % 5 == 0 , nums))
print("Numbers divisible by 3 & 5 are: ", checkDivisiblityBy3And5)

# 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all numbers
print("\n9. Program to get product of all numbers fron list using reduce() in lambda function")
productOfAllSums = reduce(lambda No1, No2 : No1 * No2, nums)
print("Product of all numbers from list: ", productOfAllSums)

# 10. Write a lambda function using filter() which accepts a list of numbers and returns a count of all even numbers.
print("\n10. Program to get count of all even numbers using filter() in lambda function")
EvenNums = list(filter(lambda No: No % 2 == 0, nums))
print("Count of Even Numbers from list: ", len(EvenNums))