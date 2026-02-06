a = int(input())
nums = input().split()
arr = []
for i in range(a):
    arr.append(int(nums[i]))

prev_fr = 0
curr_fr = 0
mx_fr = 0
mx_int = 0
for i in range(a):
    for j in range(a):
        if arr[i] == arr[j]:
            curr_fr+=1

    if curr_fr > mx_fr:
        mx_fr = curr_fr
        mx_int = arr[i]

    elif curr_fr == mx_fr:
        if mx_int > arr[i]:
            mx_int = arr[i]

    prev_fr = curr_fr
    curr_fr = 0
print(mx_int)