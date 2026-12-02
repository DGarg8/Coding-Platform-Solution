// Problem: Roman to Integer
// Platform: leetcode
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/roman-to-integer/description/
// Solved on: 2026-12-02T18:53:18.192Z

class Solution:
    def romanToInt(self, s: str) -> int:
        check = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        result = check[s[-1]]
        for i in range(len(s)-2,-1,-1):
            if check[s[i]] < check[s[i+1]]:
                result -= check[s[i]]
            else:
                result += check[s[i]] 
        return result