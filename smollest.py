arr = [23,4,56,12,45,67]
def smollest(arr):
    # return [x for x in arr if x < 10]
    smollest = [0]
    for i in arr:
        if i < smollest[0]:
            smollest[0] = i
    return smollest


print("smollest elements in array:", smollest(arr))