def sec_larg(arr):
    sort_arr = sorted(arr)
    rev_sort = []
    for i in range(len(sort_arr)-1,-1,-1):
        rev_sort.append(sort_arr[i])

    for j in range(len(rev_sort)):
        if rev_sort[j] == rev_sort[j+1]:
            print("None")
            break
        else:
            print(rev_sort[1])
            break

arr= [-1, -2, -3]
sec_larg(arr)

