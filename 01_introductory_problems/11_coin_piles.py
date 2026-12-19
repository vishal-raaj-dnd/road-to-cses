"""
Problem: <Problem Name>
Category: <Category Name>
Order: <##>
Link: https://cses.fi/problemset/task/<id>
Approach: <Brief explanation of the algorithm/idea>
Time: O(?)
Space: O(?)
"""

import sys

input = sys.stdin.readline


def solve() -> None:
    n=int(input())
    for i in range(n):
        a,b=map(int,input().split())
        print( "YES" if (a+b)%3==0 and max(a,b)<=2*min(a,b) else "NO")



    

if __name__ == "__main__":
    solve()
