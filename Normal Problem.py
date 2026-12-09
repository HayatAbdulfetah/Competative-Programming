t = int(input())
for _ in range(t):
  a = input()
  s = ""
  for i in range(len(a)):
    if a[i] == "q":
      s += "p"
    elif a[i] == "p":
      s += "q"
    else:
      s += a[i]

  print(s)

# Codeforces problem link--> https://codeforces.com/problemset/problem/2044/B
