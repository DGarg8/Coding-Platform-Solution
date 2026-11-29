// Problem: Find the Mirror Exception
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-the-mirror-exception/
// Solved on: 2026-11-29T03:20:07.342Z

class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            temp = 0
            j = i
            while i>0:
                rem = i%10
                temp = temp*10 +rem
                i = i//10
            if temp not in nums:
                return j
        return -1