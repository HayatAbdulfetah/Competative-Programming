t = int(input())
for _ in range(t):
  n = int(input())
  a = list(map(int, input().split()))

  if a.count(2) % 2 != 0:
    print(-1)
  elif all(x == 1 for x in a):
    print(1)
  else:
    print(2)
    
# Codeforces problem link --> https://codeforces.com/problemset/problem/1788/A
