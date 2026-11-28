// Problem: Counting Words With a Given Prefix
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/counting-words-with-a-given-prefix/
// Solved on: 2026-11-28T19:51:04.668Z

class Solution:
    def prefixCount(self, words: list[str], pref: str) -> int:
        count = 0
        for i in words:
            if i.startswith(pref):
                count+=1
        return count