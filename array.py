import numpy as np
# arr=np.random.randint(1,64,(8,8))
arr=np.array([
 [13 ,41 ,58, 22, 33, 11, 25, 11],
 [23 ,17 ,28 ,27 ,61, 47, 42, 61],
 [34 ,29 ,53 ,62 ,21 , 5 , 2, 20],
 [49 ,41 ,55 , 4 ,41 ,38 ,37 ,48],
 [58 ,48 ,38 , 4 ,33 ,57, 36, 39],
 [16 ,45 , 5 ,28 ,51 ,25 ,16 ,42],
 [63, 61, 24, 53, 28, 17,  6, 40],
 [53 , 2 ,29 ,59 ,46  ,8 ,40 ,46]
])

new_arr=(np.zeros((6,6)))
# print(new_arr)

# arr1=arr[0:3,0:3]

i=0
for x in range(0,6):
    j=0
    for y in range(0,6):
       s=np.sum(arr[i:i+3,j:j+3])
       new_arr[i,j]=s
       j+=1
    i+=1


print(new_arr)
