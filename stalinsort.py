import random

list = []
for i in range(30):
    list.append(random.randint(1,100))
print(list)

#stalin sort
max = 0
survivors = 0
terminated = 0
sortedlist = []
for i in list:
    if max<i:
        max = i
        sortedlist.append(i)
        survivors += 1
    else:
        #TERMINATED
        terminated += 1

print(sortedlist)
print('Number of survivors: ',survivors)
print('Number of people terminated: ',terminated)