// Problem: Ribbon Cut
// Platform: codechef
// Language: false
// Verdict: Accepted
// URL: https://www.codechef.com/viewsolution/1395595752
// Solved on: 2026-11-29T04:16:35.193Z

import java.util.*;
import java.lang.*;
import java.io.*;

class Codechef
{
	public static void main (String[] args) throws java.lang.Exception
	{
		// your code goes here
		Scanner sc = new Scanner(System.in);
		int n = sc.nextInt();
		boolean check = false;
		int x = (n/2) +1;
		for(int i = 1; i<x && check == false; i++ ){
		  //  System.out.println(n-i+" "+i);
		    if((n-i)/i == 2 && (n-i)%i == 0){
		        check = true;
		    }
		}
		if(check==false) System.out.println("no");
		else System.out.println("yes");

	}
}
