n, m = map(int, input().split())
arr = list(map(int, input().split()))

arr.sort()
ans = 0

ans = sum(arr[:m])
print(ans * -1)

# Codeforces problem link --> https://codeforces.com/problemset/problem/34/B
