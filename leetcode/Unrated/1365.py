// Problem: How Many Numbers Are Smaller Than the Current Number
// Platform: leetcode
// Language: Python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/description/
// Solved on: 2026-12-02T19:18:14.796Z

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        temp = nums.copy()
        ans = []
        temp.sort()
        for i in nums:
            ans.append(temp.index(i))
        return ans 