

# Q5: Predict the output:
# 	s = "Python"
# 	print(id(s))
# 	s = s+"3"
# 	print(id(s))
# 	Explain the reason for change/ no change in id()
print("\nThis is an example to demonstrate the change in memory address of a variable when its value is changed")
s = "Python"
print(id(s))
s = s+"3"
print(id(s))

# Q10. What is the difference between:
# 	range(1, 10)
# 	range(1, 10, 2)
# 	Explain the parameters.
print("\nThis is an example to demonstrate the difference between range(1, 10) and range(1, 10, 2)")
r1 = range(1, 10)
r2 = range(1, 10, 2)
print("range(1, 10):", list(r1))
print("range(1, 10, 2):", list(r2))

# Q9. Predict the output:
# 	r = range(5)
# 	print(r)
# 	print(list(r))
r = range(5)
print(r)
print(list(r))

# Q7. Predict the output:
# 	d = { 1: "One", 1: "One", 2: "Two"}
# 	print(d)
# 	Why does this happen?

d = { 1: "One", 1: "Oe", 2: "Two"}
print(d)

# Q3. Predict the output:
# 			lst = [10,20,30]
# 			tpl = (10,20,30)
# 			lst[0] = 100
# 			tpl[0] = 100
# 	Which line will raise an error and why?
print("\nThis is an example to demonstrate the difference between mutable and immutable data types in Python")
lst = [10,20,30]
tpl = (10,20,30)
lst[0] = 100
tpl[0] = 100



