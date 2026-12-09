t = int(input())

for _ in range(t):
    a = input()
    s = ""

    for ch in a[::-1]:
        if ch == "p":
            s += "q"
        elif ch == "q":
            s += "p"
        else:
            s += "w"

    print(s)

# Codeforces problem link--> https://codeforces.com/problemset/problem/2044/B
