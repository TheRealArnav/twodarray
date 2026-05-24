import numpy as np
import time

list1 = [1,2,3,4]


print(type(list1))

array1 = np.array(list1)

print(type(array1))

array1 = array1 + 2

print(array1)


for i in range(len(list1)):
    list1[i] = list1[i]+2
    
    
print(list1)


start = time.time()

"""list2 = []
for i in range(1000000):
    list2.append(i)

end = time.time()
print(end-start)


start = time.time()

array2 = np.arange(0,1000000)
end = time.time()

print(end-start)"""


list2 = [54,21,"red"]
array = np.array(list2)
print(array)


array3 = np.zeros(5)
print(array3)


array4 = np.array(([1,2,6],[3,4,6]))
print(array4)

print(array4.ndim)
print(array4.shape)



array5 = np.random.permutation(np.arange(0,100))
print(array5)
print(array5.ndim)





array7 = np.random.permutation(np.arange(0,10))
print(array7)
#array7 = array7.reshape(2,5)
print(array7)


sortedarray = np.sort(array7)
print(sortedarray)

print(sortedarray[[2,4,5]])







array10 = np.random.randint(1,10,10)
print(array10,array10[2:6])
print(array10[0:10:2])
print(array10[0:10])
print(array10[::-1])
print(array10[[2,5,6,9]])



array6 = np.random.randint(1,10,(2,5))
print(array6)

print(array6[0:2,0:4])

print(array10[array10%2 == 0])
print(array10[array10>5])

array11 = np.linspace(0,10,4)
print(array11)
array11 = np.arange(0,10,2)
print(array11)



list1 = [1,2,3,4]
list2 = [1,2,3,4]
list3 = list1+list2
print(list3)
array12 = np.arange(0,10)
array13 = np.arange(0,10)
print(array12)
print(array13)
print(array12+array13)
print(array12*2+array13)