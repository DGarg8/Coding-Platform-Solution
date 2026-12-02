// Problem: Add Binary
// Platform: leetcode
// Language: Java
// Verdict: Accepted
// URL: https://leetcode.com/problems/add-binary/description/
// Solved on: 2026-12-02T19:05:17.543Z

class Solution {
    public String addBinary(String a, String b) {
        int i = a.length()-1, j = b.length()-1;
        int carry = 0;
        StringBuffer result = new StringBuffer();
        while(i>=0 || j>=0 || carry==1){
            int sum = carry;
            if(i>=0){ 
                sum += a.charAt(i) - '0';
                i--;
            }
            if (j>=0){ 
                sum += b.charAt(j) - '0';
                j--;
            }
            result.append(sum%2);
            carry = sum/2;           
        }
        return result.reverse().toString();

    }
}