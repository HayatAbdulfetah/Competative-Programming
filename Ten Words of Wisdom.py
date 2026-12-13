t = int(input())

for _ in range(t):
    n = int(input())
    best = 0
    winner = 0

    for i in range(1, n + 1):
        a, b = map(int, input().split())

        if a <= 10 and b > best:
            best = b
            winner = i

    print(winner)

# Codeforces problem link --> https://codeforces.com/problemset/problem/1850/B
