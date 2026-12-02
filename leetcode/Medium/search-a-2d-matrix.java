// Problem: Search a 2D Matrix
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: java
// Verdict: Accepted
// URL: https://leetcode.com/problems/search-a-2d-matrix/
// Solved on: 2026-12-02T20:45:39.432Z

class Solution {
    public boolean searchMatrix(int[][] matrix, int target) {
        int row = matrix.length;
        int col = matrix[0].length;
        int i =0;
        int j = col-1;
        while(i<row && j>=0){
            if(matrix[i][j]==target){
                return true;
            }
            else if (target>matrix[i][j]){
                i++;
            }
            else{
                j--;
            }
        }
        return false;
    }
}