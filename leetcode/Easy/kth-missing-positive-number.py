// Problem: Kth Missing Positive Number
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/kth-missing-positive-number/
// Solved on: 2026-12-09T02:46:30.558Z

class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        lst = []
        i = 1
        while(len(lst)<k):
            if i not in arr:
                lst.append(i)
            i+=1
        return lst[k-1]