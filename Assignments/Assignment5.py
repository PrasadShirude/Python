# Q2: Predict the output:
# 	b = bytes([65,66,67])
# 	print(b)
# 	Explain how number are converted internally?
print("\nThis is an example to demonstrate how numbers are converted internally to bytes in Python")
b = bytes([31,66,67])
print(b)
##########################################################################################
# Q5: Predict the output:
# 	b = bytearray([65,66,67])
# 	b[0]=97
# 	print(b)
# 	Why is this allowed?
ba = bytearray([65,66,67])
ba[0]=97
print(ba)

##########################################################################################
# Q6: Predict the output:
# 	x = None
# 	print(x)
# 	print(type(x))
# 	print( x == False)
# 	Explain the results
print("\nThis is an example to demonstrate the behavior of None in Python")
x = None
print(x)
print(type(x))
print(x == False)

# Q9: Predict the output:
# s = {10,20,30,10,20}
# print(s)
# Why are some values missing
print("\nThis is an example to demonstrate the behavior of sets in Python")
s = {10,20,30,10,20}
print(s)