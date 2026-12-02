// Problem: First Bad Version
// Platform: leetcode
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/first-bad-version/
// Solved on: 2026-12-02T20:44:00.832Z

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution(object):
    def firstBadVersion(self, n):
        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left