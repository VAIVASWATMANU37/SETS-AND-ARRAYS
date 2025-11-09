import array as arr
array_num = arr.array('i', [1, 3, 5, 3, 7, 9, 3])
print("ORIGINAL ARRAY->"+str(array_num))
print("REPETITION OF THE NO. 4 ->"+str(array_num.count(4)))
array_num.reverse()
print("REVERSED ORDER OF THE ITEMS ->"+str(array_num))