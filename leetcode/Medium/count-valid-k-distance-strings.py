// Problem: Count Valid K-Distance Strings
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/count-valid-k-distance-strings/
// Solved on: 2026-11-29T03:51:17.243Z

class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        mod = 1000000007
        return (pow(26, k, mod) * pow(25, n-k, mod)) % mod