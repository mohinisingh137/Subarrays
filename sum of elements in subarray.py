# Read input
N = int(input())
arr = list(map(int, input().split()))
L, R = map(int, input().split())
# Convert 1-based to 0-based index
L -= 1
R -= 1
total_sum = 0
for i in range(L, R + 1):
    total_sum += arr[i]

print(total_sum)
