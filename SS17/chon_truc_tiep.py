def selection_sort(a):
    for i in range(len(a)):
        k = i
        for j in range(i + 1, len(a)):
            if a[j] < a[k]:
                k = j
        a[i], a[k] = a[k], a[i]

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
selection_sort(arr)
print("danh sách sắp xếp tăng dần theo chọn trực tiếp: ")
for item in arr:
    print(item, " ", end=" ")

print()