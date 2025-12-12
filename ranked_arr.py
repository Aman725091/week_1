#replace the elements by its rank in the array

arr = [20,13,26,2,98,6]

# sort_arr = sorted(set(arr))
# ranked_map = {}
# for i in range(len(sort_arr)):
#     ranked_map[sort_arr[i]] = i + 1
# ranked_arr = []
# for num in arr:
#     ranked_arr.append(ranked_map[num])
# print("ranked array ",ranked_arr)
def rank_array(arr):
    sort_arr = sorted(set(arr))
    ranked_map = {}
    for i in range(len(sort_arr)):
        ranked_map[sort_arr[i]] = i + 1
    ranked_arr = []
    for num in arr:
        ranked_arr.append(ranked_map[num])
    return ranked_arr
print("ranked array ", rank_array(arr))