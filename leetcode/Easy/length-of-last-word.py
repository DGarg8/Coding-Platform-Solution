// Problem: Length of Last Word
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/length-of-last-word/
// Solved on: 2026-11-28T19:42:25.805Z

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        lst = s.strip().split()
        # print(lst)
        return len(lst[-1])