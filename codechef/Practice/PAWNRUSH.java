// Problem: PAWNRUSH
// Platform: codechef
// Language: Java​
// Verdict: Accepted
// URL: https://www.codechef.com/problems/PAWNRUSH
// Solved on: 2026-11-29T04:08:33.692Z

// source not captured automatically - open the solution page and copy it manually
import java.util.*;
import java.lang.*;
import java.io.*;

class Codechef
{
	public static void main (String[] args) throws java.lang.Exception
	{
		// your code goes here
		Scanner sc = new Scanner(System.in);
		int r = sc.nextInt();
		int count = 0;
		if (r==2) {
		    count++;
		    r+=2;
		}
		for(int i = r;i<8;i++){
		    count++;
		}
        System.out.println(count);
	}
}
