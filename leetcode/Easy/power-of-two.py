// Problem: Power of Two
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/power-of-two/
// Solved on: 2026-12-02T20:54:05.899Z

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0: 
            return False
        return (n & n-1)==0

