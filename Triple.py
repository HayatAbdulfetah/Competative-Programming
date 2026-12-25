t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    count = [0] * (n + 1)
    ans = -1

    for x in arr:
        count[x] += 1

        if count[x] == 3:
            ans = x
            break

    print(ans)

# Codeforces problem link --> https://codeforces.com/problemset/problem/1669/B
