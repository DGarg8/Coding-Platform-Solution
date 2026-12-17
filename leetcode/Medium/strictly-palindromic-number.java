// Problem: Strictly Palindromic Number
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: java
// Verdict: Accepted
// URL: https://leetcode.com/problems/strictly-palindromic-number/
// Solved on: 2026-12-17T16:13:44.845Z

class Solution {
    public boolean isStrictlyPalindromic(int n) {
        for (int i = n-2; i>=2; i--){
            String b = Integer.toString(n, i);
            String ch = new StringBuilder(b).reverse().toString();
            if (!b.equals(ch)) return false;
        }
        return true;
        
    }
}