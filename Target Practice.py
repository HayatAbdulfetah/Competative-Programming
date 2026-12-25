t = int(input())
for _ in range(t):
    ans = 0
    
    for i in range(10):
        s = input()
        
        for j in range(10):
            if s[j] == "X":
                score = min(i, j, 9-i, 9-j) + 1
                ans += score
    print(ans)
  
# Codeforces problem link --> https://codeforces.com/problemset/problem/1873/C
