// Problem: Length Of Last Word
// Platform: leetcode
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/length-of-last-word/description/
// Solved on: 2026-11-28T19:43:15.859Z

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        lst = s.strip().split()
        # print(lst)
        return len(lst[-1])