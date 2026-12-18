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
    if n==2 or n==3:
        print("NO SOLUTION")
    else:
        print(*range(2,n+1,2),*range(1,n+1,2))


    

if __name__ == "__main__":
    solve()
