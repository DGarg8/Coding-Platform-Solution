// Problem: Two Sum
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: java
// Verdict: Accepted
// URL: https://leetcode.com/problems/two-sum/
// Solved on: 2026-11-28T19:39:19.612Z

class Solution {
    public int[] twoSum(int[] nums, int target) {
        int[] output = new int[2];
        if((nums[0]+nums[nums.length-1])==target){
            output[0] = 0;
            output[1] = nums.length-1;
            return output;
        }
        for(int j=0; j<nums.length-1;j++){
            for(int i=j+1;i<=nums.length-1;i++)
            if ((nums[i]+nums[j])==target){
                output[0] = j;
                output[1] = i;
                return output;
            }
        }
        
        return output;
   }
}