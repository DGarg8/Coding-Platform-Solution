// Problem: MUL123
// Platform: codechef
// Contest: START251D
// Rating/Difficulty: START251D
// Language: Java
// Verdict: Accepted
// URL: https://www.codechef.com/START251D/problems/MUL123?tab=statement
// Solved on: 2026-11-29T04:02:01.404Z

import java.util.*;
import java.lang.*;
import java.io.*;

class Codechef
{
	public static void main (String[] args) throws java.lang.Exception
	{
		// your code goes here
		Scanner sc = new Scanner(System.in);
		int t = sc.nextInt();
		for (int i =0; i<t;i++){
		    sc.nextLine();
		    int n = sc.nextInt();
		    if (n%3==0) System.out.println(0);
		    else if ((n+1)%3==0) System.out.println(1);
		    else if ((n+5-(n%5))%3==0) System.out.println(1);
		    else System.out.println(2);
		    
		}

	}
}