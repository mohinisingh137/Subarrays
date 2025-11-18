# Read input
N = int(input())
nums = list(map(int, input().split()))
# Kadane's Algorithm
max_sum = float('-inf')
current_sum = 0
for x in nums:
    current_sum += x
    if current_sum > max_sum:
        max_sum = current_sum
    if current_sum < 0:
        current_sum = 0
print(max_sum)
