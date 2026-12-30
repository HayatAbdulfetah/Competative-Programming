n, q = map(int, input().split())
arr = sorted(map(int, input().split()), reverse=True)

prefix = [0]

for x in arr:
    prefix.append(prefix[-1] + x)

for _ in range(q):
    x, y = map(int, input().split())
    print(prefix[x] - prefix[x-y])
  
# Codeforces problem link --> https://codeforces.com/problemset/problem/1697/B
