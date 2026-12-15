t = int(input())

for _ in range(t):
    n = int(input())
    ans = []

    for i in range(n):
        row = input()
        ans.append(row.index("#") + 1)

    print(*ans[::-1])

# Codeforces problem link --> https://codeforces.com/problemset/problem/2009/B
