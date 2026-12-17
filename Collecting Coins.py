t = int(input())

for _ in range(t):
    a, b, c, n = map(int, input().split())

    mx = max(a, b, c)
    needed = (mx - a) + (mx - b) + (mx - c)

    if n >= needed and (n - needed) % 3 == 0:
        print("YES")
    else:
        print("NO")

# Codeforces problem link --> https://codeforces.com/problemset/problem/1294/A
