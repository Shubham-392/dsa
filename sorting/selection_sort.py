def selection_sort(arr:list[int]):
    # select the minimum first and then swap
    for i in range(len(arr)-2):
        min = i
        for j in range(i+1, len(arr)-1):
            if arr[j] < arr[i]:
                min = j

        arr[i], arr[min] = arr[min], arr[i]
