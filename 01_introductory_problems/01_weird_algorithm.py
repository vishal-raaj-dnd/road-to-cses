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
    while n!=1:
        if n%2==0:
            n=n//2
            print(n,end=" ")
        else:
            n=n*3 +1
            print(n,end=" ")

    

if __name__ == "__main__":
    solve()
