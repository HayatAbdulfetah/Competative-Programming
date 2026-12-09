n, m = map(int, input().split())
arr = list(map(int, input().split()))

arr.sort()
ans = sum(x for x in arr[:m] if x < 0)

print(-ans)

# Codeforces problem link --> https://codeforces.com/problemset/problem/34/B
