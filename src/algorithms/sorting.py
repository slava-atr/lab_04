def insertion_sort(data: list[int]) -> list[int]:
    arr = data.copy()

    for i in range(1, len(arr)):
        current = arr[i]
        j = i
        while j > 0 and arr[j - 1] > current:
            arr[j] = arr[j - 1]
            j -= 1
        arr[j] = current

    return arr


def quick_sort(data: list[int]) -> list[int]:
    if len(data) <= 1:
        return data.copy()
    
    pivot = data[len(data) // 2]
    left, equal, right = [], [], []

    for num in data:
        if num < pivot:
            left.append(num)
        elif num > pivot:
            right.append(num)
        else:
            equal.append(num)
    
    return quick_sort(left) + equal + quick_sort(right)