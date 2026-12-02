t = int(input())
for _ in range(t):
  s = input()
  n = len(s)

  if s[:n//2] == s[n//2:]:
    print("YES")
  else:
    print("NO")

    
# Codeforces problem link --> https://codeforces.com/problemset/problem/1619/A
