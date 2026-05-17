import array as arr
a=arr.array('i', [1,3,5,3,7,9,3])
print(str(a))
print("3 appears: ",a.count(3)," times")
print("reverse array: ",a[::-1])