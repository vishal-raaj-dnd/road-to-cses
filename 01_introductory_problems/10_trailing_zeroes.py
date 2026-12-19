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
    count = 0
    mod=5
    while n:
        n//=mod
        mod*=5
        count+=1
    print(count)



    

if __name__ == "__main__":
    solve()
