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
    li=map(int,input().split())
    sum=(n*(n+1))//2
    for num in li:
        sum-=num
    print(sum)
    

    

if __name__ == "__main__":
    solve()
