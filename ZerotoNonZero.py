arr = [1,2,4,0,6,0,0,5,6,7]
def ZeroToEnd(arr):
    count = 0
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[i],arr[count] = arr[count],arr[i]
            count += 1
ZeroToEnd(arr)
for i in arr:
    print(i,end = " ")

