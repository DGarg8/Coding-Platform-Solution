// Problem: EXAMRES
// Platform: codechef
// Language: Python3​
// Verdict: Accepted
// URL: https://www.codechef.com/START267D/problems/EXAMRES
// Solved on: 2026-12-02T14:53:24.762Z

# cook your dish here
def isPass(a,b,c):
    if (a<35 or b<35 or c<35):
        return "FAIL"
    if (a+b+c<120):
        return "FAIL"
    return "PASS"
#main
a,b,c = map(int, input().split())
print(isPass(a,b,c))