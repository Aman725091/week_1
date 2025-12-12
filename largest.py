arr = [90,34,2,4,56,78]
def Largest(arr):
    Largest = 0
    for i in arr:

        if i > Largest:
            Largest = i
        return Largest
    
print("largest element in array:", Largest(arr))
#replace the elements by its rank in the array