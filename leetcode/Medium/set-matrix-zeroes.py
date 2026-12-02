// Problem: Set Matrix Zeroes
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/set-matrix-zeroes/
// Solved on: 2026-12-02T18:46:53.029Z

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        col = {}
        for i in matrix:
            for j in range(len(i)):
                if i[j]==0:
                    col[j] = 0
        for i in matrix:
            for j in range(len(i)):
                if i.count(0):
                    i[j]=0
            for j in col:
                i[j]=0
                          
        