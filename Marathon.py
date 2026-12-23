t = int(input())
for _ in range(t):
    a, b, c, d = map(int, input().split())
    
    count = sum(x > a for x in (b, c, d))
    print(count)
  
# Codeforces problem link --> https://codeforces.com/problemset/problem/1692/A
