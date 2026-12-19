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
    total=2**n
    mod=10**9 + 7
    print(total % mod)



    

if __name__ == "__main__":
    solve()
