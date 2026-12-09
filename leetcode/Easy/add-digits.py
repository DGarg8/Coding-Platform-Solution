// Problem: Add Digits
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/add-digits/
// Solved on: 2026-12-09T00:25:08.903Z

class Solution:
    def addDigits(self, num: int) -> int:
        while(num>=10):
            add = 0
            while(num>0):
                add = add+num%10
                num = num//10
            if add<10:
                return add
            num = add
        return num