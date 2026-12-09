// Problem: Ugly Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/ugly-number/
// Solved on: 2026-12-09T01:34:59.015Z

class Solution:
    def isUgly(self, n: int) -> bool:
        if n<=0:
            return False
        for i in [2,3,5]:
            while(n%i) == 0:
                n = n//i
        return n==1