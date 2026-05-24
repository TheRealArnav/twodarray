import numpy as np




radius = np.arange(1,10)

height = np.arange(1,10)



print((2*3.1415*radius*height)+2*3.1415*radius*radius)








array2 = np.arange(0,49)
array2 = array2.reshape(7,7)
print(array2)

print(array2[2:5,2:5])

print(array2[0:1,0:])
print(array2[0:,6:7])

print(array2[0,array2[0]>2])

