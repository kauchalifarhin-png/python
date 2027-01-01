s1="photosynthesis"
print(s1[0:5])
print(s1[0:4])
print(s1[0:11:2])
print(s1[0:13:2])
print(s1[0:13:3])
print(s1[ :8])
print(s1[4: ])
print(s1[ : ])
l1 = [11,22,33,44,55]
l2=l1
l2=[11,22,33,44,55]
print(l1)
print(l2)
print(l1==l2)
print(l1 is l2)
l1=[11,22,33,44,55]
l2=l1[ : ]
print(l1==l2)
print(l1 is l2)

import copy
l1=[11,22,33,44,55]
l2=copy.copy(l1)
print(l2)
l2.append(20)
l1.append(60)
print(l2)
print(l1)
l2 = copy.deepcopy(l1)
print(l2)
l1.append(60)
print(l2)
print(l1)
# shallow copy:IF WE MAKE CHANGES IN NESTED LIST IT WILL CHANGE AUTOMATICALLY IN OTHER BCS THEY SHARED COMMON NESTED LIST IN MEMORY
l1= [[11,22,33],44,55]
l2=copy.copy(l1)
print(l2)
l1.append(50)
l1[0].append(10)
print(l1)
print(l2)
# Deep copy:IF WE MAKE ANY CHANGES IT WILL NOT GET AFFECTED IN OTHER BCZ IN DEEPCOPY THEY DONT SHARED COMMON LIST BOTH THE LIST ARE HAVING DIFFERENT REFERENCE LOCATION IN MEMORY
l1=[[11,22,33],44,55]
l2=copy.deepcopy(l1)
print(l2)
l1[0].append(10)
l1.append(50)
print(l1)
print(l2)



