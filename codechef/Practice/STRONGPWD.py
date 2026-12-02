// Problem: STRONGPWD
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/START267D/problems/STRONGPWD
// Solved on: 2026-12-02T15:09:51.951Z

t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()

    ans = 0
    cnt = 1

    for i in range(1, n):
        if s[i] == s[i - 1]:
            cnt += 1
        else:
            ans += cnt // 3
            cnt = 1

    ans += cnt // 3  # last group

    print(ans)
