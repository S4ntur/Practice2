a = int(input())
nums = input().split()
arr = []
for i in range(a):
    arr.append(int(nums[i])**2)
    print(arr[i], end=' ')

