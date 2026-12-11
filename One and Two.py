t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    total = a.count(2)

    if total % 2 != 0:
        print(-1)
        continue

    half = total // 2
    count = 0

    for i in range(n - 1):
        if a[i] == 2:
            count += 1

        if count == half:
            print(i + 1)
            break

# Codeforces problem link --> https://codeforces.com/problemset/problem/1788/A
