import array as arr
array1 = arr.array('i',[1,2,3,4,5,3,2,4])
print("The original array is:"+str(array1))
array2 = array1.count(3)
print("The occurence of 3 in the arry is:"+str(array2))
array1.reverse()
print("The reversed format of the array is:"+str(array1))