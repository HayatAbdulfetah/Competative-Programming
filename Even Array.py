t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    even = odd = 0

    for i in range(n):
        if i % 2 != a[i] % 2:
            if i % 2 == 0:
                even += 1
            else:
                odd += 1

    print(even if even == odd else -1)
  
# Codeforces problem link --> https://codeforces.com/problemset/problem/1367/B
