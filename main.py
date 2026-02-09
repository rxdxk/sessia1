def process_arrays(arr1, arr2):
    unique_count = 0
    for x in arr1:
        if x not in arr2:
            unique_count += 1
    for x in arr2:
        if x not in arr1:
            unique_count += 1

    arr1 = [x if x in arr2 else 0 for x in arr1]
    
    def custom_sort(arr):
        positives = sorted([x for x in arr if x > 0])
        negatives = sorted([x for x in arr if x <= 0], reverse=True)
        return positives + negatives
    
    arr1 = custom_sort(arr1)
    arr2 = custom_sort(arr2)
    
    return arr1, arr2, unique_count

def input_array(prompt):
    try:
        return [int(x) for x in input(prompt).split()]
    except:
        print("Введіть тільки числа через пробіл, напр. 1 2 3")
        return input_array(prompt)

arr1 = input_array("Введіть масив 1 (через пробіл): ")
arr2 = input_array("Введіть масив 2 (через пробіл): ")

arr1_sorted, arr2_sorted, unique_count = process_arrays(arr1, arr2)

print("Неоднакових елементів:", unique_count)
print("Оброблений масив 1:", arr1_sorted)
print("Оброблений масив 2:", arr2_sorted)