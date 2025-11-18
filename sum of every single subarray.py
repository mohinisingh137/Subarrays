# Read input
N = int(input())
arr = list(map(int, input().split()))
# Print sum of all subarrays
for i in range(N):           
    current_sum = 0
    for j in range(i, N):    
        current_sum += arr[j]
        print(current_sum)
