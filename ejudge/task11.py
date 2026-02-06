f = input().split()
a = int(f[0])
l = int(f[1])
x = int(f[2])
nums = input().split()
arr = []

for i in range(a):
    arr.append(int(nums[i]))
left = l-1
right = x-1

while left<right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -=1

for num in arr:
    print(num, end=' ')