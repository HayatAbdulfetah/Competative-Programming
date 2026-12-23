t = int(input())

for _ in range(t):
    a, b = map(int, input().split())

    diff = abs(a - b)
    ans = (diff + 9) // 10

    print(ans)
  
# Codeforces problem link --> https://codeforces.com/problemset/problem/1409/A
