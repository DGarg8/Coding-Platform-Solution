// Problem: Find First and Last Position of Element in Sorted Array
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: java
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
// Solved on: 2026-12-09T07:45:59.255Z

class Solution {
    public int[] searchRange(int[] nums, int target) {
        int left = binSearch(nums, target, true);
        int right = binSearch(nums, target, false);
        int[] result = {left,right};
        return result;
    }  
    public int binSearch(int[] nums, int target, boolean leftInd){
        int low =0, high= nums.length-1;
        int i=-1;
        while(low<=high){
            int mid = low+(high-low)/2;
            if (target>nums[mid]) low = mid+1;
            else if (target<nums[mid]) high = mid-1;
            else{
                i=mid;
                if (leftInd) high = mid-1;
                else low = mid+1;
            }
        }
        return i;
    }
     
}